const { useState, useEffect, useRef, useMemo } = React;

const MODES = {
  SEA_FCL: ['Tàu biển (FCL)', '#0369a1'],
  SEA_LCL: ['Tàu biển (LCL)', '#0369a1'],
  RAIL_CROSS_BORDER: ['Đường sắt', '#7e22ce'],
  ROAD_CROSS_BORDER: ['Đường bộ', '#047857'],
  AIR_CARGO: ['Hàng không', '#b45309'],
};
const CUSTOMS = {
  DECLARATION_READY: 'Sẵn sàng khai báo',
  IN_CUSTOMS: 'Đang thông quan',
  CLEARED: 'Đã thông quan',
  IN_TRANSIT: 'Đang vận chuyển',
  ARRIVED: 'Đã đến nơi',
};
const REGIONS = { ASEAN: 'ASEAN', EAST_ASIA: 'Đông Á', EU: 'Châu Âu (EU)', NORTH_AMERICA: 'Bắc Mỹ' };
const ENDPOINT = '/api/international';
const formatNumber = new Intl.NumberFormat('vi-VN', { maximumFractionDigits: 2 }).format;
const fieldClass = 'block w-full rounded-lg border border-sky-200 bg-white px-3 py-2 mt-1';
const cardClass = 'rounded-2xl border border-sky-100 bg-white p-4 shadow-sm';
const writeRoles = ['Admin', 'Manager', 'Dispatcher'];

function InternationalView({ user, showToast }) {
  const [data, setData] = useState(null);
  const [loadError, setLoadError] = useState('');
  const [form, setForm] = useState({
    origin_hub_id: '', destination_hub_id: '', cargo_weight_tons: 10,
    cargo_volume_cbm: 20, cargo_value_usd: 25000, hs_code: '8471.30', incoterm: 'FOB',
  });
  const [comparison, setComparison] = useState(null);
  const [pending, setPending] = useState('');
  const [modeFilter, setModeFilter] = useState('');
  const [regionFilter, setRegionFilter] = useState('');
  const busy = useRef(false);
  const canWrite = writeRoles.includes(user?.role);

  useEffect(() => {
    const request = new AbortController();
    apiFetch(ENDPOINT + '/overview', { signal: request.signal }).then((result) => {
      setData(result);
      setForm((current) => ({
        ...current,
        origin_hub_id: result.hubs.find((hub) => hub.hub_code === 'VNCLI')?.id ?? result.hubs[0]?.id ?? '',
        destination_hub_id: result.hubs.find((hub) => hub.hub_code === 'NLRTM')?.id ?? result.hubs[1]?.id ?? '',
      }));
    }).catch((error) => { if (error.name !== 'AbortError') setLoadError(error.message); });
    return () => request.abort();
  }, []);

  const hubs = useMemo(() => new Map((data?.hubs || []).map((hub) => [hub.id, hub])), [data?.hubs]);
  const routes = useMemo(() => (data?.shipments || []).flatMap((shipment) => {
    const source = hubs.get(Number(shipment.origin_hub_id));
    const target = hubs.get(Number(shipment.destination_hub_id));
    const mode = MODES[shipment.transport_mode];
    if (!source || !target || !mode) return [];
    const coordinate = (hub) => [hub.lat, hub.lng];
    return [{ color: mode[1], geometry: [coordinate(source), coordinate(target)],
      stops: [source, target].map((hub) => ({
        lat: hub.lat, lng: hub.lng, label: String(hub.hub_code).replace(/[^A-Z0-9-]/gi, ''),
      })),
    }];
  }), [data?.shipments, hubs]);

  function handleField(event) {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
    setComparison(null);
  }

  async function handleCompare(event) {
    event.preventDefault();
    if (busy.current) return;
    if (Number(form.origin_hub_id) === Number(form.destination_hub_id)) {
      showToast('Cảng đi và cảng đến phải khác nhau.', 'error');
      return;
    }
    busy.current = true;
    setPending('quote');
    setComparison(null);
    try {
      const result = await apiFetch(ENDPOINT + '/quote-compare', { method: 'POST', body: JSON.stringify(form) });
      setComparison({ input: form, quotes: result.quotes });
    } catch (error) {
      showToast(error.message, 'error');
    } finally {
      busy.current = false;
      setPending('');
    }
  }

  async function handleCreate(mode) {
    if (!canWrite || !comparison || busy.current) return;
    busy.current = true;
    setPending('create');
    try {
      const shipment = await apiFetch(ENDPOINT + '/shipments', {
        method: 'POST',
        body: JSON.stringify({ ...comparison.input, transport_mode: mode }),
      });
      const destination = hubs.get(Number(comparison.input.destination_hub_id));
      setData((current) => {
        const created = { ...comparison.input, ...shipment, destination_region: destination?.region };
        const kpis = { ...current.kpis, shipment_count: current.kpis.shipment_count + 1 };
        Object.keys(kpis).filter((key) => key !== 'shipment_count').forEach((key) => {
          kpis[key] += Number(created[key]) || 0;
        });
        return { ...current, shipments: [created, ...current.shipments], kpis };
      });
      setComparison(null);
      showToast('Đã tạo vận đơn ' + shipment.shipment_code);
    } catch (error) {
      showToast(error.message, 'error');
    } finally {
      busy.current = false;
      setPending('');
    }
  }

  async function handleCustoms(shipmentId, customsStatus) {
    if (!canWrite || busy.current) return;
    busy.current = true;
    setPending('customs');
    try {
      await apiFetch(ENDPOINT + `/shipments/${shipmentId}/customs`, {
        method: 'PATCH', body: JSON.stringify({ customs_status: customsStatus }),
      });
      setData((current) => ({ ...current, shipments: current.shipments.map((shipment) =>
        shipment.id === shipmentId ? { ...shipment, customs_status: customsStatus } : shipment
      ) }));
      showToast('Đã cập nhật trạng thái hải quan');
    } catch (error) {
      showToast(error.message, 'error');
    } finally {
      busy.current = false;
      setPending('');
    }
  }

  if (loadError) return <p role="alert" className="text-red-700">{loadError}</p>;
  if (!data) return <p role="status">Đang tải vận đơn quốc tế…</p>;

  const { kpis } = data;
  const activeCount = data.shipments.filter((shipment) => shipment.customs_status !== 'ARRIVED').length;
  const seaRailSavings = data.shipments
    .filter((shipment) => ['SEA_FCL', 'SEA_LCL', 'RAIL_CROSS_BORDER'].includes(shipment.transport_mode))
    .reduce((total, shipment) => total + (Number(shipment.co2_saved_vs_air_kg) || 0), 0);
  const visibleShipments = data.shipments.filter((shipment) =>
    (!modeFilter || shipment.transport_mode === modeFilter) &&
    (!regionFilter || shipment.destination_region === regionFilter)
  );

  return (
    <div className="space-y-5 text-sm">
      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 xl:grid-cols-4">
        {[
          ['Vận đơn đang vận hành', formatNumber(activeCount)],
          ['Sản lượng quốc tế', `${formatNumber(kpis.cargo_weight_tons)} tấn · ${formatNumber(kpis.cargo_volume_cbm)} CBM`],
          ['Chi phí logistics', `${formatNumber(kpis.total_cost_usd)} USD · ${formatNumber(kpis.total_cost_vnd)} ₫`],
          ['CO₂ tiết kiệm (biển, sắt) và CBAM tham chiếu', `${formatNumber(seaRailSavings)} kg CO₂ · ${formatNumber(kpis.cbam_carbon_tax_usd)} USD`],
        ].map(([label, value]) => (
          <div key={label} className={cardClass}>
            <p className="font-semibold text-slate-600">{label}</p>
            <p className="text-lg font-bold text-brand-700">{value}</p>
          </div>
        ))}
      </div>

      <section className={cardClass}>
        <h3 className="text-base font-bold">Bản đồ tuyến vận tải quốc tế</h3>
        <p className="mb-3 text-slate-600">Các đường nối thể hiện điểm đi và đến của vận đơn.</p>
        <EcoLeafletMap depot={{ lat: 10.755, lng: 106.791, name: 'Việt Nam' }} routes={routes}
          defaultTheme="voyager" heightClass="h-[380px]" zoom={2} openDepotPopup={false} />
        <ul className="mt-3 flex flex-wrap gap-4">
          {Object.entries(MODES).filter(([mode]) => mode !== 'SEA_LCL').map(([mode, [label, color]]) => (
            <li key={mode} className="inline-flex items-center gap-2">
              <span aria-hidden="true" className="inline-block h-1 w-4 rounded" style={{ backgroundColor: color }} />
              {mode === 'SEA_FCL' ? 'Tàu biển' : label}
            </li>
          ))}
        </ul>
      </section>

      <section className={cardClass}>
        <h3 className="text-base font-bold">So sánh báo giá đa phương thức</h3>
        <p className="mb-3 text-slate-600">Chi phí hải quan và carbon CBAM là ước tính tham chiếu theo mô hình vận tải.</p>
        <form onSubmit={handleCompare}>
          <fieldset disabled={!!pending} className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
            {[['origin_hub_id', 'Cảng đi'], ['destination_hub_id', 'Cảng đến']].map(([name, label]) => (
              <label key={name}>{label}
                <select name={name} className={fieldClass} value={form[name]} onChange={handleField} required>
                  <option value="">Chọn cảng</option>
                  {data.hubs.map((hub) => <option key={hub.id} value={hub.id}>{hub.hub_code} · {hub.name}</option>)}
                </select>
              </label>
            ))}
            {[
              ['cargo_weight_tons', 'Trọng lượng (tấn)', .001, 1000000],
              ['cargo_volume_cbm', 'Thể tích (CBM)', .001, 1000000],
              ['cargo_value_usd', 'Giá trị lô hàng (USD)', 0, 1000000000],
            ].map(([name, label, min, max]) => (
              <label key={name}>{label}
                <input name={name} type="number" min={min} max={max} step="any" required
                  className={fieldClass} value={form[name]} onChange={handleField} />
              </label>
            ))}
            <label>Mã HS
              <input name="hs_code" className={fieldClass} required maxLength={10} value={form.hs_code}
                pattern="[0-9]{4}(\.[0-9]{2}(\.[0-9]{2})?|[0-9]{2}([0-9]{2})?)?" onChange={handleField} />
            </label>
            <label>Incoterms 2020
              <select name="incoterm" className={fieldClass} value={form.incoterm} onChange={handleField}>
                {['EXW', 'FOB', 'CIF', 'DAP', 'DDP'].map((term) => <option key={term}>{term}</option>)}
              </select>
            </label>
            <button className="self-end min-h-10 rounded-lg bg-brand-600 px-3 font-bold text-white disabled:opacity-50">
              {pending === 'quote' ? 'Đang so sánh…' : 'So sánh các phương thức'}
            </button>
          </fieldset>
        </form>
        {comparison && (
          <div className="mt-4 overflow-x-auto">
            <table className="w-full text-left">
              <caption className="sr-only">Báo giá tham chiếu theo phương thức</caption>
              <thead className="bg-sky-50">
                <tr>{['Phương thức', 'Cước (USD)', 'Tổng (USD)', 'Số ngày', 'CO₂ (kg)', 'CBAM tham chiếu (USD)', ...(canWrite ? ['Thao tác'] : [])].map((label) =>
                  <th key={label} scope="col" className="p-2">{label}</th>)}</tr>
              </thead>
              <tbody>{comparison.quotes.map((quote) => (
                <tr key={quote.transport_mode} className="border-b border-sky-100">
                  <th scope="row" className="p-2">{MODES[quote.transport_mode][0]}</th>
                  {['freight_cost_usd', 'total_cost_usd', 'estimated_transit_days', 'co2_emission_kg', 'cbam_carbon_tax_usd'].map((key) =>
                    <td key={key} className="p-2 tabular-nums">{formatNumber(quote[key])}</td>)}
                  {canWrite && <td className="p-2">
                    <button type="button" disabled={!!pending} className="min-h-9 rounded-lg bg-emerald-50 px-3 font-bold text-emerald-800 disabled:opacity-50"
                      onClick={() => handleCreate(quote.transport_mode)}>
                      {pending === 'create' ? 'Đang tạo…' : 'Tạo vận đơn'}
                    </button>
                  </td>}
                </tr>
              ))}</tbody>
            </table>
          </div>
        )}
      </section>

      <section className={cardClass}>
        <div className="mb-3 flex flex-wrap items-end gap-3">
          <h3 className="mr-auto text-base font-bold">Vận đơn và thông quan</h3>
          <label>Phương thức
            <select className={fieldClass} value={modeFilter} onChange={(event) => setModeFilter(event.target.value)}>
              <option value="">Tất cả</option>
              {Object.entries(MODES).map(([mode, [label]]) => <option key={mode} value={mode}>{label}</option>)}
            </select>
          </label>
          <label>Khu vực đích
            <select className={fieldClass} value={regionFilter} onChange={(event) => setRegionFilter(event.target.value)}>
              <option value="">Tất cả</option>
              {Object.entries(REGIONS).map(([code, label]) => <option key={code} value={code}>{label}</option>)}
            </select>
          </label>
        </div>
        {visibleShipments.length ? (
          <div className="overflow-x-auto">
            <table className="w-full text-left">
              <caption className="sr-only">Vận đơn quốc tế và trạng thái hải quan</caption>
              <thead className="bg-sky-50">
                <tr>{['Mã vận đơn', 'Tuyến', 'Phương thức', 'Incoterm', 'Hải quan'].map((label) => <th key={label} scope="col" className="p-2">{label}</th>)}</tr>
              </thead>
              <tbody>{visibleShipments.map((shipment) => (
                <tr key={shipment.id} className="border-b border-sky-100">
                  <th scope="row" className="whitespace-nowrap p-2">{shipment.shipment_code}</th>
                  <td className="whitespace-nowrap p-2">{hubs.get(Number(shipment.origin_hub_id))?.hub_code} → {hubs.get(Number(shipment.destination_hub_id))?.hub_code}</td>
                  <td className="p-2">{MODES[shipment.transport_mode]?.[0]}</td>
                  <td className="p-2">{shipment.incoterm}</td>
                  <td className="p-2">{canWrite ? (
                    <select aria-label={`Hải quan ${shipment.shipment_code}`} className={fieldClass} disabled={!!pending}
                      value={shipment.customs_status} onChange={(event) => handleCustoms(shipment.id, event.target.value)}>
                      {Object.entries(CUSTOMS).map(([status, label]) => <option key={status} value={status}>{label}</option>)}
                    </select>
                  ) : CUSTOMS[shipment.customs_status]}</td>
                </tr>
              ))}</tbody>
            </table>
          </div>
        ) : <p>Không có vận đơn phù hợp.</p>}
      </section>
    </div>
  );
}

Object.assign(window, { InternationalView });
