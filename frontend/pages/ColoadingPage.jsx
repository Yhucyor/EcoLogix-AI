const { useState, useEffect, useRef, useMemo } = React;

const COLOAD_API = '/api/coloading';
const COLOAD_MODES = {
  BACKHAUL_EMPTY: 'Chiều về rỗng',
  PARTIAL_LOAD: 'Tải dư',
};
const COLOAD_NUMBER = new Intl.NumberFormat('vi-VN', { maximumFractionDigits: 3 });
const COLOAD_PANEL = 'rounded-2xl border border-emerald-950/10 bg-white shadow-sm';
const COLOAD_ACTION = 'inline-flex items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-bold transition focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-emerald-600 disabled:cursor-not-allowed disabled:opacity-50';
const COLOAD_PRIMARY = COLOAD_ACTION + ' bg-emerald-700 text-white hover:bg-emerald-800';

function ColoadingIcon({ name, className = '' }) {
  return <i className={`fa-solid fa-${name} ${className}`} aria-hidden="true" />;
}

function signedColoadingValue(value, format = COLOAD_NUMBER.format) {
  return (value > 0 ? '+' : '') + format(value || 0);
}

function ColoadingKpis({ listings, matches }) {
  const capacity = listings.reduce((sum, trip) => sum + trip.available_load_kg, 0);
  const total = (key) => matches.reduce((sum, match) => sum + match[key], 0);
  const cards = [
    ['truck-fast', 'bg-sky-50 text-sky-700', 'Chuyến xe đang mở ghép', COLOAD_NUMBER.format(listings.length), `${COLOAD_NUMBER.format(capacity)} kg tải trống khả dụng`],
    ['coins', 'bg-amber-50 text-amber-700', 'Doanh thu tăng thêm', fmtVnd(total('host_extra_revenue_vnd')), 'Công ty A · Chủ xe'],
    ['wallet', 'bg-violet-50 text-violet-700', 'Chi phí tiết kiệm', fmtVnd(total('shipper_saved_vnd')), 'Công ty B · So với thuê xe riêng'],
    ['leaf', 'bg-emerald-50 text-emerald-700', 'CO₂ cắt giảm', `${COLOAD_NUMBER.format(total('co2_saved_kg'))} kg`, 'Từ các đơn ghép đã xác nhận'],
  ];

  return (
    <section aria-label="Chỉ số ghép chuyến" aria-live="polite" className="grid grid-cols-2 gap-3 xl:grid-cols-4">
      {cards.map(([icon, tone, label, value, detail]) => (
        <article key={label} className={`${COLOAD_PANEL} min-w-0 p-3.5 sm:p-5`}>
          <span className={`mb-3 grid h-9 w-9 place-items-center rounded-xl ${tone}`}><ColoadingIcon name={icon} /></span>
          <h3 className="text-xs font-bold text-slate-600 sm:text-sm">{label}</h3>
          <p className="mt-1 break-words text-xl font-extrabold tracking-tight text-slate-900 tabular-nums sm:text-2xl">{value}</p>
          <p className="mt-1 text-xs leading-relaxed text-slate-600">{detail}</p>
        </article>
      ))}
    </section>
  );
}

function ColoadingTripCard({ trip, selected, own, onSelect }) {
  const plate = trip.plate_number || 'Chưa có biển số';
  const loadLabel = `${COLOAD_NUMBER.format(trip.available_load_kg)} / ${COLOAD_NUMBER.format(trip.max_load_kg)} kg`;
  return (
    <button type="button" aria-pressed={selected} onClick={onSelect}
      className={`w-full rounded-xl border p-3.5 text-left transition focus-visible:outline focus-visible:outline-2 focus-visible:outline-emerald-600 ${selected ? 'border-emerald-500 bg-emerald-50/80' : 'border-slate-200 bg-white hover:border-emerald-400'}`}>
      <span className="flex flex-wrap items-center justify-between gap-2">
        <span className="font-mono text-sm font-bold text-slate-900">{plate}</span>
        <span className="rounded-md bg-white px-2 py-1 text-[11px] font-bold text-emerald-800 ring-1 ring-inset ring-emerald-200">
          {trip.status === 'FULL' ? 'Đã đầy tải' : COLOAD_MODES[trip.trip_mode]}
        </span>
      </span>
      {!own && <span className="mt-2 block text-xs text-slate-600">{trip.host_company_name}</span>}
      <span className="mt-2 block text-sm font-semibold leading-snug text-slate-800">{trip.origin_name} → {trip.dest_name}</span>
      <span className="mt-3 flex flex-wrap justify-between gap-1 text-xs text-slate-700">
        <span>Tải trống</span>
        <strong>{loadLabel}</strong>
      </span>
      <progress className="mt-1.5 block h-2 w-full overflow-hidden rounded-full accent-emerald-600"
        aria-label={`Tải trống xe ${plate}`} aria-valuetext={loadLabel} value={trip.available_load_kg} max={trip.max_load_kg} />
      <span className="mt-3 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600">
        <span><ColoadingIcon name="clock" className="mr-1" />{trip.departure_window}</span>
        <strong className="text-emerald-800">Giảm {COLOAD_NUMBER.format(trip.discount_pct)}%</strong>
      </span>
    </button>
  );
}

function escapeColoadingPopup(text) {
  const escapes = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  return String(text ?? '').replace(/[&<>"']/g, (character) => escapes[character]);
}

function coloadingCargoStops(request) {
  if (!request) return [];
  return [['pickup', 'Lấy hàng (Pickup)'], ['dropoff', 'Giao hàng (Dropoff)']].map(([key, label]) => ({
    lat: request[`${key}_lat`],
    lng: request[`${key}_lng`],
    popup: `<b>${label}</b><br/>${escapeColoadingPopup(request[`${key}_name`])}<br/>${escapeColoadingPopup(request.shipper_company_name)}`,
  }));
}

function useColoadingRoadPath(points) {
  const key = JSON.stringify(points);
  const [result, setResult] = useState(null);
  useEffect(() => {
    const coordinates = JSON.parse(key);
    if (coordinates.length < 2) return;
    const controller = new AbortController();
    apiFetch('/api/routing/road-geometry', {
      method: 'POST',
      body: JSON.stringify({ coordinates }),
      signal: controller.signal,
    }).then((data) => {
      if (!controller.signal.aborted) {
        setResult({ key, geometry: data.snapped && data.points?.length >= 2 ? data.points : null });
      }
    }).catch(() => {
      if (!controller.signal.aborted) setResult({ key, geometry: null });
    });
    return () => controller.abort();
  }, [key]);
  return result?.key === key ? result : null;
}

function ColoadingCorridor({ trip, candidates, confirmed }) {
  const origin = { lat: trip.origin_lat, lng: trip.origin_lng, name: escapeColoadingPopup(trip.origin_name) };
  const destination = {
    lat: trip.dest_lat,
    lng: trip.dest_lng,
    popup: `<b>Điểm đích chiều về</b><br/>${escapeColoadingPopup(trip.dest_name)}`,
  };
  const coordinates = (stops) => stops.map(({ lat, lng }) => ({ lat, lng }));
  const directGeometry = (stops) => stops.map(({ lat, lng }) => [lat, lng]);
  const baseStops = [origin, destination];
  const cargoStops = coloadingCargoStops(confirmed?.request);
  const mergedStops = [origin, ...cargoStops, destination];
  const basePath = useColoadingRoadPath(coordinates(baseStops));
  const mergedPath = useColoadingRoadPath(confirmed ? coordinates(mergedStops) : []);
  // Explicit geometry keeps both routes one-way in EcoLeafletMap.
  const routes = [
    {
      color: '#2563eb',
      geometry: basePath?.geometry || directGeometry(baseStops),
      stops: [destination, ...candidates.flatMap(coloadingCargoStops)],
    },
    ...(confirmed ? [{
      color: '#047857',
      geometry: mergedPath?.geometry || directGeometry(mergedStops),
      stops: cargoStops,
    }] : []),
  ];
  const resolving = !basePath || (confirmed && !mergedPath);
  const snapped = basePath?.geometry && (!confirmed || mergedPath?.geometry);

  return (
    <section aria-labelledby="coloading-map-title" className={`${COLOAD_PANEL} min-w-0 p-4 sm:p-5`}>
      <div className="mb-3 flex flex-wrap items-start justify-between gap-2">
        <div className="min-w-0">
          <h3 id="coloading-map-title" className="text-base font-extrabold text-slate-900">Bản đồ hành lang ghép chuyến</h3>
          <p className="mt-1 text-xs leading-relaxed text-slate-600">{trip.origin_name} → {trip.dest_name}</p>
        </div>
        <span className="rounded-full bg-slate-100 px-2.5 py-1 text-xs font-semibold text-slate-700">
          {resolving ? 'Đang tìm tuyến đường bộ' : snapped ? 'Tuyến đường bộ' : 'Tuyến nối các điểm'}
        </span>
      </div>
      {/* The shared legend assumes all supplied geometry has been snapped. */}
      <div className="[&>div>div:first-child>div:last-child]:hidden">
        <EcoLeafletMap depot={origin} routes={routes} heightClass="h-[300px]" defaultTheme="voyager" openDepotPopup={false} />
      </div>
      <div className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-xs text-slate-600">
        <span><span className="mr-1.5 inline-block h-0.5 w-4 align-middle bg-blue-600" />Tuyến chiều về và điểm hàng đề xuất</span>
        {confirmed && <span><span className="mr-1.5 inline-block h-0.5 w-4 align-middle bg-emerald-700" />Tuyến ghép đơn đã nhận</span>}
      </div>
      {confirmed && <p className="mt-2 text-xs font-semibold text-emerald-800">Lấy tại {confirmed.request.pickup_name} → Giao tại {confirmed.request.dropoff_name}</p>}
    </section>
  );
}

function ColoadingRecommendation({ match, request, onAccept, pending, canAccept }) {
  return (
    <article className="rounded-xl border border-slate-200 bg-white p-4">
      <div className="flex flex-wrap items-start justify-between gap-2">
        <div className="min-w-0">
          <h4 className="break-words text-sm font-extrabold text-slate-900">{match.shipper_company_name}</h4>
          <p className="mt-1 break-words text-sm text-slate-700">{match.cargo_description} · <strong>{COLOAD_NUMBER.format(match.weight_kg)} kg</strong></p>
        </div>
        <span className="rounded-lg bg-emerald-100 px-2.5 py-1 text-xs font-extrabold text-emerald-900">{COLOAD_NUMBER.format(match.match_score_pct)}% AI Match</span>
      </div>
      {request && <p className="mt-2 text-xs font-semibold leading-relaxed text-slate-700"><ColoadingIcon name="route" className="mr-1.5 text-emerald-700" />{request.pickup_name} → {request.dropoff_name}</p>}
      <p className="mt-1 text-xs text-slate-600">
        {request?.time_window && <span>{request.time_window} · </span>}
        {match.time_window_overlaps ? 'Khung giờ phù hợp' : <strong className="text-amber-800">Cần thống nhất lại khung giờ</strong>}
      </p>
      <dl className="mt-3 grid grid-cols-2 gap-x-3 gap-y-2 rounded-lg bg-slate-50 p-3 text-xs sm:grid-cols-4">
        {[
          ['Độ lệch đường', `${signedColoadingValue(match.detour_distance_km)} km`],
          ['Doanh thu thêm', signedColoadingValue(match.host_extra_revenue_vnd, fmtVnd)],
          ['Đối tác tiết kiệm', fmtVnd(match.shipper_saved_vnd)],
          ['Thay đổi phát thải', `${signedColoadingValue(-match.co2_saved_kg)} kg CO₂`],
        ].map(([label, value]) => (
          <div key={label}>
            <dt className="text-slate-600">{label}</dt>
            <dd className="mt-0.5 break-words font-extrabold tabular-nums text-slate-900">{value}</dd>
          </div>
        ))}
      </dl>
      {canAccept && <button type="button" className={`${COLOAD_PRIMARY} mt-3 w-full sm:w-auto`}
        onClick={() => onAccept(match)} disabled={pending !== null}>
        <ColoadingIcon name="handshake" />{pending === match.request_id ? 'Đang xác nhận…' : 'Nhận ghép đơn này lên xe'}
      </button>}
    </article>
  );
}

function ColoadingField({ label, name, type = 'text', required = true, children, ...props }) {
  const className = 'mt-1.5 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-emerald-600 focus:ring-emerald-600';
  return (
    <label className="block min-w-0 text-xs font-bold text-slate-700">
      {label}
      {children
        ? <select name={name} required={required} className={className} {...props}>{children}</select>
        : <input name={name} type={type} required={required} className={className} {...props} />}
    </label>
  );
}

function ColoadingLocation({ title, prefix }) {
  return (
    <fieldset className="min-w-0 rounded-xl border border-slate-200 px-3 pb-3">
      <legend className="px-1 text-xs font-extrabold text-slate-900">{title}</legend>
      <ColoadingField label="Tên địa điểm" name={`${prefix}_name`} maxLength={255} />
      <div className="mt-2 grid grid-cols-2 gap-2">
        <ColoadingField label="Vĩ độ" name={`${prefix}_lat`} type="number" min={-90} max={90} step="any" placeholder="10.8505" />
        <ColoadingField label="Kinh độ" name={`${prefix}_lng`} type="number" min={-180} max={180} step="any" placeholder="106.7718" />
      </div>
    </fieldset>
  );
}

const COLOAD_NUMERIC_FIELDS = new Set([
  'origin_lat', 'origin_lng', 'dest_lat', 'dest_lng', 'pickup_lat', 'pickup_lng', 'dropoff_lat', 'dropoff_lng',
  'max_load_kg', 'available_load_kg', 'rate_per_ton_km', 'discount_pct', 'weight_kg', 'standalone_cost_vnd', 'offered_coload_fee_vnd',
]);

function ColoadingPostForm({ kind, onCreated, showToast }) {
  const [mode, setMode] = useState('BACKHAUL_EMPTY');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [receipt, setReceipt] = useState('');
  const listing = kind === 'listings';
  const isEmptyBackhaul = mode === 'BACKHAUL_EMPTY';
  const weightProps = { type: 'number', min: 0.001, max: 999999999.999, step: 0.001 };

  async function submit(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const fields = Object.fromEntries(new FormData(form));
    const { start, end, ...values } = fields;
    setError('');
    setReceipt('');
    if (start === end) {
      setError('Giờ bắt đầu và giờ kết thúc phải khác nhau.');
      return;
    }
    const payload = Object.fromEntries(Object.entries(values)
      .map(([name, value]) => [name, value.trim()])
      .filter(([, value]) => value !== '')
      .map(([name, value]) => [name, COLOAD_NUMERIC_FIELDS.has(name) ? Number(value) : value]));
    payload[listing ? 'departure_window' : 'time_window'] = `${start} - ${end}`;
    if (listing) {
      if (isEmptyBackhaul) payload.available_load_kg = payload.max_load_kg;
      else if (payload.available_load_kg >= payload.max_load_kg) {
        setError('Với chuyến ghép tải dư, tải trống phải nhỏ hơn tải trọng tối đa.');
        return;
      }
    }
    setBusy(true);
    try {
      const created = await apiFetch(`${COLOAD_API}/${kind}`, { method: 'POST', body: JSON.stringify(payload) });
      form.reset();
      setMode('BACKHAUL_EMPTY');
      setReceipt(listing
        ? `Đã mở ghép chuyến xe ${created.plate_number}.`
        : `Đã đăng đơn “${created.cargo_description}”. Đơn đang chờ doanh nghiệp khác nhận ghép.`);
      onCreated(kind, created);
      showToast?.(listing ? 'Đã đăng chuyến ghép.' : 'Đã gửi yêu cầu ghép hàng.');
    } catch (err) {
      setError(err.message.includes('[object Object]') ? 'Vui lòng kiểm tra lại thông tin đã nhập.' : err.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <form onSubmit={submit} className="mt-4">
      <fieldset disabled={busy} className="space-y-4">
        <legend className="mb-3 text-sm font-extrabold text-slate-900">{listing ? 'Đăng chuyến xe mở ghép' : 'Gửi yêu cầu ghép hàng'}</legend>
        {listing ? (
          <>
            <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
              <ColoadingField label="Biển số xe" name="plate_number" maxLength={64} placeholder="51C-892.45" />
              <ColoadingField label="Loại xe (không bắt buộc)" name="vehicle_type" maxLength={255} required={false} />
              <ColoadingField label="Nhiên liệu" name="fuel_type" defaultValue="Diesel">
                <option value="Diesel">Diesel</option><option value="Electric">Điện</option>
              </ColoadingField>
              <ColoadingField label="Chế độ ghép chuyến" name="trip_mode" value={mode} onChange={(event) => setMode(event.target.value)}>
                {Object.entries(COLOAD_MODES).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
              </ColoadingField>
            </div>
            <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
              <ColoadingField label="Tải trọng tối đa (kg)" name="max_load_kg" {...weightProps} />
              {isEmptyBackhaul
                ? <p className="self-end rounded-lg bg-emerald-50 px-3 py-2 text-xs text-emerald-900">Có thể dùng toàn bộ tải trọng cho chiều về rỗng.</p>
                : <ColoadingField label="Tải trống (kg)" name="available_load_kg" {...weightProps} />}
              <ColoadingField label="Đơn giá (đ/tấn/km)" name="rate_per_ton_km" type="number" min={0.01} max={1000000000} step="any" defaultValue={11000} />
              <ColoadingField label="Giảm giá (%)" name="discount_pct" type="number" min={0} max={100} step="any" defaultValue={35} />
            </div>
          </>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            <ColoadingField label="Tên hàng" name="cargo_description" maxLength={2000} placeholder="Thực phẩm đóng gói" />
            <ColoadingField label="Trọng lượng (kg)" name="weight_kg" {...weightProps} />
            <ColoadingField label="Chi phí thuê riêng (đ, tùy chọn)" name="standalone_cost_vnd" type="number" min={1} max={1e15} required={false} />
            <ColoadingField label="Cước đề xuất (đ, tùy chọn)" name="offered_coload_fee_vnd" type="number" min={0} max={1e15} required={false} />
          </div>
        )}
        <div className="grid gap-3 sm:grid-cols-2">
          <ColoadingLocation title={listing ? 'Điểm xuất phát chiều về' : 'Điểm lấy hàng'} prefix={listing ? 'origin' : 'pickup'} />
          <ColoadingLocation title={listing ? 'Kho đích chiều về' : 'Điểm giao hàng'} prefix={listing ? 'dest' : 'dropoff'} />
        </div>
        <div className="grid gap-3 sm:grid-cols-2">
          <ColoadingField label="Khung giờ bắt đầu" name="start" type="time" defaultValue={listing ? '13:00' : '13:30'} />
          <ColoadingField label="Khung giờ kết thúc" name="end" type="time" defaultValue={listing ? '17:00' : '16:30'} />
        </div>
        {error && <p role="alert" className="text-sm font-semibold text-red-700">{error}</p>}
        {receipt && <p role="status" className="rounded-lg bg-emerald-50 p-3 text-sm font-semibold text-emerald-800">{receipt}</p>}
        <button type="submit" className={COLOAD_PRIMARY}>
          <ColoadingIcon name={listing ? 'truck' : 'box'} />{busy ? 'Đang gửi…' : listing ? 'Đăng chuyến xe' : 'Gửi yêu cầu ghép'}
        </button>
      </fieldset>
    </form>
  );
}

function ColoadingView({ user, showToast }) {
  const [market, setMarket] = useState(null);
  const [marketError, setMarketError] = useState('');
  const [refresh, setRefresh] = useState(0);
  const [selectedId, setSelectedId] = useState(null);
  const [recommendationState, setRecommendationState] = useState(null);
  const [postedRequests, setPostedRequests] = useState([]);
  const [confirmed, setConfirmed] = useState([]);
  const [focusedRequestId, setFocusedRequestId] = useState(null);
  const [accepting, setAccepting] = useState(null);
  const [acceptError, setAcceptError] = useState('');
  const [formKind, setFormKind] = useState('listings');
  const formRef = useRef(null);
  const mapRef = useRef(null);
  const canWrite = ['Admin', 'Manager', 'Dispatcher'].includes(user?.role);
  const ownTrip = (trip) => trip.company_id != null && trip.company_id === user?.company_id;

  useEffect(() => {
    const controller = new AbortController();
    apiFetch(`${COLOAD_API}/marketplace`, { signal: controller.signal }).then((data) => {
      if (!controller.signal.aborted) {
        setMarket({ ...data, revision: refresh });
        setMarketError('');
      }
    }).catch((error) => {
      if (!controller.signal.aborted) setMarketError(error.message);
    });
    return () => controller.abort();
  }, [refresh]);

  const openTrips = useMemo(() => (market?.listings || [])
    .filter((trip) => trip.available_load_kg > 0 && Object.hasOwn(COLOAD_MODES, trip.trip_mode))
    .sort((first, second) => {
      const companyId = user?.company_id;
      const priority = (trip) => 2 * Number(trip.company_id === companyId) + Number(trip.trip_mode === 'BACKHAUL_EMPTY');
      return priority(second) - priority(first);
    }), [market?.listings, user?.company_id]);
  const closedTrip = confirmed.find((item) => item.listing.id === selectedId)?.listing;
  const selected = openTrips.find((trip) => trip.id === selectedId) ||
    (closedTrip?.status === 'FULL' ? closedTrip : openTrips[0]);
  const selectedTripId = selected?.id;
  const selectedCapacity = selected?.available_load_kg;
  const recommendationKey = `${selectedTripId}:${selectedCapacity}:${market?.revision}`;
  const requestById = useMemo(() => new Map(
    [...postedRequests, ...(market?.requests || [])].map((request) => [request.id, request])
  ), [market?.requests, postedRequests]);

  useEffect(() => {
    if (!selectedTripId || !selectedCapacity) return;
    const controller = new AbortController();
    apiFetch(`${COLOAD_API}/recommend-matches?listing_id=${selectedTripId}`, { signal: controller.signal })
      .then((data) => {
        if (!controller.signal.aborted) setRecommendationState({ key: recommendationKey, items: data.recommendations });
      }).catch((error) => {
        if (!controller.signal.aborted) setRecommendationState({ key: recommendationKey, error: error.message });
      });
    return () => controller.abort();
  }, [selectedTripId, selectedCapacity, recommendationKey]);

  const suggestions = recommendationState?.key === recommendationKey ? recommendationState : null;
  const candidates = (selectedCapacity > 0 ? suggestions?.items || [] : [])
    .filter((match) => !(market?.matches || []).some((record) => record.request_id === match.request_id));
  const confirmedForTrip = confirmed.filter((item) => item.listing.id === selectedTripId);
  const focusedMatch = confirmedForTrip.find((item) => item.request.id === focusedRequestId) || confirmedForTrip[0];

  function selectTrip(trip) {
    setSelectedId(trip.id);
    setFocusedRequestId(null);
    setAcceptError('');
  }

  function reload() {
    setMarketError('');
    setRefresh((value) => value + 1);
  }

  function openForm(kind) {
    setFormKind(kind);
    formRef.current?.scrollIntoView({ block: 'start' });
  }

  function onCreated(kind, record) {
    if (kind === 'listings') {
      setMarket((previous) => previous && { ...previous, listings: [record, ...previous.listings] });
      selectTrip(record);
    } else {
      setPostedRequests((previous) => [record, ...previous]);
    }
    reload();
  }

  async function accept(match) {
    if (!selected || !ownTrip(selected) || !canWrite || accepting !== null) return;
    const listingId = selected.id;
    setSelectedId(listingId);
    setAccepting(match.request_id);
    setAcceptError('');
    try {
      const result = await apiFetch(`${COLOAD_API}/accept-match`, {
        method: 'POST',
        body: JSON.stringify({ listing_id: listingId, request_id: match.request_id }),
      });
      const { listing, request } = result;
      setMarket((previous) => previous && ({
        ...previous,
        listings: previous.listings.flatMap((trip) => {
          if (trip.id !== listing.id) return [trip];
          return listing.status === 'FULL' ? [] : [listing];
        }),
        requests: previous.requests.filter((item) => item.id !== request.id),
        matches: [result.match, ...previous.matches.filter((item) => item.id !== result.match.id)],
      }));
      setConfirmed((previous) => [result, ...previous.filter((item) => item.request.id !== request.id)]);
      setFocusedRequestId(request.id);
      showToast?.(`Đã nhận ghép đơn “${request.cargo_description}”.`);
      reload();
    } catch (error) {
      setAcceptError(error.message);
      reload();
    } finally {
      setAccepting(null);
    }
  }

  const ownSelected = selected && ownTrip(selected);
  const partnerHint = !selected ? '' : ownSelected
    ? (canWrite ? '' : 'Tài khoản của bạn có quyền xem gợi ý ghép chuyến.')
    : 'Chủ xe xác nhận đơn ghép cho chuyến này. Chủ hàng có thể đăng yêu cầu để chủ xe xem xét.';

  return (
    <div className="space-y-5 text-slate-900">
      <header className="rounded-2xl bg-gradient-to-br from-[#123d32] via-[#115340] to-[#08724e] p-5 text-white shadow-card sm:p-7">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div className="max-w-2xl">
            {user?.company_name && <p className="mb-2 flex items-center gap-2 text-xs font-bold text-emerald-100"><ColoadingIcon name="building" />{user.company_name}</p>}
            <h1 className="text-2xl font-extrabold tracking-tight sm:text-3xl">Ghép chuyến liên doanh nghiệp</h1>
            <p className="mt-2 max-w-lg text-sm leading-relaxed text-emerald-50">Tận dụng tải trống chiều về để nhận thêm hàng cùng tuyến, tiết kiệm cước và giảm phát thải.</p>
          </div>
          {canWrite && (
            <div className="flex flex-wrap gap-2">
              <button type="button" onClick={() => openForm('listings')} className={`${COLOAD_ACTION} bg-white text-emerald-900 hover:bg-emerald-50`}>
                <ColoadingIcon name="truck" />Đăng chuyến xe
              </button>
              <button type="button" onClick={() => openForm('requests')} className={`${COLOAD_ACTION} border border-white/50 bg-white/10 text-white hover:bg-white/20`}>
                <ColoadingIcon name="box" />Đăng đơn tìm xe
              </button>
            </div>
          )}
        </div>
      </header>

      {marketError && (
        <div role="alert" className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-800">
          <span>{marketError}</span><button type="button" onClick={reload} className="font-bold underline">Thử lại</button>
        </div>
      )}
      {!market && !marketError && <p role="status" className={`${COLOAD_PANEL} p-5 text-sm text-slate-600`}>Đang tải thị trường ghép chuyến…</p>}
      {market && (
        <>
          <ColoadingKpis listings={openTrips} matches={market.matches} />
          <section aria-labelledby="coloading-matching-title" className="space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 id="coloading-matching-title" className="text-base font-extrabold sm:text-xl"><ColoadingIcon name="robot" className="mr-2 text-emerald-700" />AI khớp lệnh ghép chuyến liên công ty</h2>
              <button type="button" onClick={reload} disabled={accepting !== null} className={`${COLOAD_ACTION} border border-slate-200 bg-white text-slate-700 hover:bg-slate-50`}>
                <ColoadingIcon name="rotate" />Làm mới
              </button>
            </div>
            <div className="grid items-start gap-4 lg:grid-cols-[minmax(16rem,1fr)_minmax(0,2fr)]">
              <section aria-label="Chuyến xe mở ghép" className={`${COLOAD_PANEL} min-w-0 p-4`}>
                <h3 className="text-sm font-extrabold">Chuyến xe mở ghép</h3>
                <div className="mt-3 max-h-[540px] space-y-2 overflow-y-auto p-0.5">
                  {selected?.status === 'FULL' && <ColoadingTripCard trip={selected} selected own onSelect={() => selectTrip(selected)} />}
                  {openTrips.map((trip) => (
                    <ColoadingTripCard key={trip.id} trip={trip} selected={trip.id === selectedTripId} own={ownTrip(trip)} onSelect={() => selectTrip(trip)} />
                  ))}
                  {!openTrips.length && <p className="py-3 text-sm text-slate-600">Hiện chưa có chuyến xe còn tải trống.</p>}
                </div>
              </section>
              <div className="min-w-0 space-y-3">
                {selected ? (
                  <>
                    <div ref={mapRef} className="scroll-mt-32">
                      <ColoadingCorridor trip={selected}
                        candidates={candidates.map((match) => requestById.get(match.request_id)).filter(Boolean)}
                        confirmed={focusedMatch} />
                    </div>
                    <section aria-labelledby="coloading-recommendations-title" className={`${COLOAD_PANEL} p-4 sm:p-5`}>
                      <h3 id="coloading-recommendations-title" className="text-base font-extrabold">Đơn hàng phù hợp từ doanh nghiệp khác</h3>
                      {partnerHint && <p className="mt-2 text-sm text-slate-600">{partnerHint}</p>}
                      {confirmedForTrip.length > 0 && (
                        <ul aria-label="Đơn đã nhận trên chuyến này" className="mt-3 space-y-2">
                          {confirmedForTrip.map(({ request }) => (
                            <li key={request.id}>
                              <button type="button" onClick={() => {
                                setFocusedRequestId(request.id);
                                mapRef.current?.scrollIntoView({ block: 'start' });
                              }} className="w-full rounded-lg bg-emerald-50 p-3 text-left text-xs font-semibold text-emerald-900 hover:bg-emerald-100">
                                <ColoadingIcon name="circle-check" className="mr-1.5" />Đã nhận · {request.cargo_description} ({COLOAD_NUMBER.format(request.weight_kg)} kg)
                                <span className="ml-2 underline">Xem tuyến ghép</span>
                              </button>
                            </li>
                          ))}
                        </ul>
                      )}
                      {acceptError && <p role="alert" className="mt-3 text-sm font-semibold text-red-700">{acceptError}</p>}
                      <div className="mt-3 space-y-2.5">
                        {selected.status === 'FULL' ? <p className="text-sm text-slate-600">Chuyến xe đã đầy tải.</p>
                          : !suggestions ? <p role="status" className="text-sm text-slate-600">Đang tìm đơn phù hợp…</p>
                            : suggestions.error ? <p role="alert" className="text-sm text-red-700">{suggestions.error}</p>
                              : candidates.length === 0 && <p className="text-sm text-slate-600">Chưa có đơn hàng phù hợp với tải trống của chuyến này.</p>}
                        {candidates.map((match) => (
                          <ColoadingRecommendation key={match.request_id} match={match} request={requestById.get(match.request_id)}
                            onAccept={accept} pending={accepting} canAccept={canWrite && ownSelected} />
                        ))}
                      </div>
                    </section>
                  </>
                ) : (
                  <p className={`${COLOAD_PANEL} p-5 text-sm text-slate-600`}>Đăng chuyến xe để xem hành lang và nhận gợi ý đơn hàng.</p>
                )}
              </div>
            </div>
          </section>
        </>
      )}

      {market && canWrite && (
        <section ref={formRef} aria-label="Đăng chuyến hoặc đăng hàng" className={`${COLOAD_PANEL} scroll-mt-32 p-4 sm:p-5`}>
          <div className="flex flex-wrap gap-2" role="group" aria-label="Vai trò ghép chuyến">
            {[['listings', 'truck', 'Công ty A · Chủ xe'], ['requests', 'box', 'Công ty B · Chủ hàng']].map(([kind, icon, label]) => (
              <button key={kind} type="button" aria-pressed={formKind === kind} onClick={() => setFormKind(kind)}
                className={`${COLOAD_ACTION} ${formKind === kind ? 'bg-emerald-700 text-white' : 'border border-slate-200 bg-white text-slate-700 hover:bg-slate-50'}`}>
                <ColoadingIcon name={icon} />{label}
              </button>
            ))}
          </div>
          <p className="mt-3 text-xs text-slate-600">Chuyến xe và đơn hàng được đăng dưới tên doanh nghiệp đang đăng nhập.</p>
          {['listings', 'requests'].map((kind) => (
            <div key={kind} hidden={formKind !== kind}>
              <ColoadingPostForm kind={kind} onCreated={onCreated} showToast={showToast} />
            </div>
          ))}
        </section>
      )}
    </div>
  );
}

Object.assign(window, { ColoadingView });
