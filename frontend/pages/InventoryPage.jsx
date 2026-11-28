const { useState, useEffect, useRef, useMemo } = React;

function buildFallbackProductSvg(name = '', category = '', sku = '') {
  const esc = (s) => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const txt = `${name} ${category} ${sku}`.toLowerCase();
  let bg1 = '#059669', bg2 = '#0284c7', title = 'ĐỒ UỐNG & GIẢI KHÁT';
  if (txt.includes('tương ớt') || txt.includes('nước chấm') || txt.includes('gia vị')) {
    bg1 = '#dc2626'; bg2 = '#f97316'; title = 'GIA VỊ & NƯỚC CHẤM';
  } else if (txt.includes('dầu')) {
    bg1 = '#d97706'; bg2 = '#eab308'; title = 'DẦU ĂN THỰC VẬT';
  } else if (txt.includes('gạo') || txt.includes('lương thực')) {
    bg1 = '#059669'; bg2 = '#0d9488'; title = 'GẠO THƠM SINH THÁI';
  } else if (txt.includes('sữa') || txt.includes('dinh dưỡng')) {
    bg1 = '#0284c7'; bg2 = '#2563eb'; title = 'SỮA & DINH DƯỠNG';
  } else if (txt.includes('cà phê') || txt.includes('trà')) {
    bg1 = '#78350f'; bg2 = '#d97706'; title = 'CÀ PHÊ & TRÀ XANH';
  } else if (txt.includes('rửa chén') || txt.includes('bột giặt') || txt.includes('hóa mỹ phẩm')) {
    bg1 = '#0891b2'; bg2 = '#0284c7'; title = 'HÓA MỸ PHẨM SINH HỌC';
  } else if (txt.includes('mì') || txt.includes('thực phẩm khô') || txt.includes('bánh')) {
    bg1 = '#ea580c'; bg2 = '#d97706'; title = 'THỰC PHẨM KHÔ & MÌ';
  }
  const sub = (name || sku || 'EcoLogix FMCG').slice(0, 34);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" width="360" height="220">` +
    `<defs><linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="${bg1}"/><stop offset="100%" stop-color="${bg2}"/></linearGradient></defs>` +
    `<rect width="360" height="220" rx="20" fill="url(#g)"/>` +
    `<circle cx="305" cy="42" r="65" fill="#ffffff" fill-opacity="0.14"/>` +
    `<rect x="96" y="54" width="76" height="68" rx="10" fill="#fde68a" stroke="#ffffff" stroke-width="2"/>` +
    `<rect x="122" y="54" width="18" height="24" fill="#fef3c7"/>` +
    `<rect x="184" y="34" width="54" height="88" rx="12" fill="#ffffff"/>` +
    `<rect x="192" y="56" width="38" height="44" rx="7" fill="${bg1}"/>` +
    `<circle cx="211" cy="78" r="9" fill="#ffffff"/>` +
    `<rect x="18" y="152" width="324" height="52" rx="14" fill="#ffffff" fill-opacity="0.95"/>` +
    `<text x="180" y="174" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="14" fill="#0f172a">${esc(title)}</text>` +
    `<text x="180" y="193" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="11.5" fill="#059669">${esc(sub)}</text>` +
    `</svg>`;
  return 'data:image/svg+xml;base64,' + window.btoa(unescape(encodeURIComponent(svg)));
}

function getOnlineProductPhoto(name = '', category = '', sku = '') {
  const txt = `${name} ${category} ${sku}`.toLowerCase();
  if (txt.includes('tương ớt') || txt.includes('nước chấm') || txt.includes('nước tương') || txt.includes('gia vị') || txt.includes('sốt')) {
    return 'https://images.unsplash.com/photo-1588166524941-3bf61a9c41db?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('dầu ăn') || txt.includes('dầu thực vật') || txt.includes('dầu')) {
    return 'https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('gạo') || txt.includes('st25') || txt.includes('lương thực') || txt.includes('ngũ cốc')) {
    return 'https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('sữa hạt') || txt.includes('organic')) {
    return 'https://images.unsplash.com/photo-1550583724-b2692b85b150?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('sữa') || txt.includes('dinh dưỡng')) {
    return 'https://images.unsplash.com/photo-1563636619-e9143da7973b?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('rửa chén') || txt.includes('tẩy rửa')) {
    return 'https://images.unsplash.com/photo-1585421514738-01798e348b17?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('bột giặt') || txt.includes('nước giặt') || txt.includes('hóa mỹ phẩm') || txt.includes('khăn giấy')) {
    return 'https://images.unsplash.com/photo-1583947215259-38e31be8751f?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('cà phê') || txt.includes('coffee')) {
    return 'https://images.unsplash.com/photo-1559056199-641a0ac8b55e?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('trà') || txt.includes('tea')) {
    return 'https://images.unsplash.com/photo-1556679343-c7306c1976bc?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('mì') || txt.includes('phở') || txt.includes('bún') || txt.includes('thực phẩm khô') || txt.includes('bánh')) {
    return 'https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?auto=format&fit=crop&w=800&q=80';
  }
  if (txt.includes('khoáng') || txt.includes('điện giải') || txt.includes('ion')) {
    return 'https://images.unsplash.com/photo-1548839140-29a749e1cf4d?auto=format&fit=crop&w=800&q=80';
  }
  return 'https://images.unsplash.com/photo-1622483767028-3f66f32aef97?auto=format&fit=crop&w=800&q=80';
}

function resolveProductImg(url, name, category, sku) {
  if (url && (String(url).startsWith('https://') || String(url).startsWith('http://'))) {
    return url;
  }
  return getOnlineProductPhoto(name, category, sku);
}
window.resolveProductImg = resolveProductImg;
window.buildFallbackProductSvg = buildFallbackProductSvg;

function WarehouseMap({ address, onLocationChange }) {
  const [position, setPosition] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!address) {
      setPosition(null);
      setError(null);
      return;
    }
    const handler = setTimeout(() => {
      const url = `https://nominatim.openstreetmap.org/search?format=json&q=${encodeURIComponent(address)}`;
      fetch(url, { headers: { 'User-Agent': 'AIinEcoApp/1.0' } })
        .then((res) => res.json())
        .then((data) => {
          if (data && data.length > 0) {
            const latNum = Number(data[0].lat);
            const lngNum = Number(data[0].lon);
            setPosition({ lat: latNum, lng: lngNum });
            setError(null);
            if (typeof onLocationChange === 'function') {
              onLocationChange(latNum, lngNum);
            }
          } else {
            setPosition(null);
            setError('Không tìm thấy vị trí');
            if (typeof onLocationChange === 'function') {
              onLocationChange(null, null);
            }
          }
        })
        .catch((e) => {
          console.error('Geocode error', e);
          setError('Lỗi khi tra cứu vị trí');
          setPosition(null);
          if (typeof onLocationChange === 'function') {
            onLocationChange(null, null);
          }
        });
    }, 500);
    return () => clearTimeout(handler);
  }, [address]);

  return (
    <div className="mt-3">
      {error && <div className="text-red-500 text-xs mb-1 font-medium">{error}</div>}
      <div className="h-[220px] w-full rounded-xl overflow-hidden border border-sky-100">
        {position ? (
          <EcoLeafletMap
            depot={position}
            routes={[]}
            heightClass="h-[220px]"
            defaultTheme="osm"
            zoom={15}
            openDepotPopup={false}
          />
        ) : (
          <div className="flex items-center justify-center h-full bg-slate-50 text-slate-400 text-xs">
            🗺️ Nhập địa chỉ để tự động định vị trên bản đồ
          </div>
        )}
      </div>
    </div>
  );
}

// ==================== 5. INVENTORY VIEW (MODULE 05) ====================
function InventoryView({ showToast, onRefreshHeader }) {
  const [tab, setTab] = useState('stock');
  const [invData, setInvData] = useState(null);
  const [whFilter, setWhFilter] = useState('');
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [skuForm, setSkuForm] = useState({ sku: 'SKU-007', name: '', category: 'Đồ uống', unit: 'Thùng', unit_price: 185000, weight_kg: 10, min_stock: 40, max_stock: 300 });
  const [whForm, setWhForm] = useState({ name: '', code: '', address: '', capacity_m3: 2500, lat: null, lng: null });
  const [txForm, setTxForm] = useState({ product_id: 1, warehouse_id: 1, to_warehouse_id: 2, trans_type: 'IN', quantity: 50, note: 'Nhập hàng bổ sung' });
  const [newImports, setNewImports] = useState(null);
  const [customImportQty, setCustomImportQty] = useState({});
  const [customImportWh, setCustomImportWh] = useState({});
  const [importingCandidate, setImportingCandidate] = useState(null);

  const loadNewImports = async () => {
    try {
      const res = await apiFetch('/api/recommendations/new-imports');
      setNewImports(res);
    } catch (err) {
      setNewImports({ summary: {}, recommendations: [] });
    }
  };

  const load = async () => {
    try {
      const qs = new URLSearchParams();
      if (whFilter) qs.set('warehouse_id', whFilter);
      if (search) qs.set('search', search);
      const d = await apiFetch(`/api/inventory?${qs.toString()}`);
      setInvData(d);
    } catch (err) { showToast(err.message, 'error'); }
  };

  useEffect(() => { load(); loadNewImports(); }, [whFilter, search]);

  const handleApproveNewProductImport = async (cand) => {
    if (importingCandidate) return;
    setImportingCandidate(cand.candidate_sku);
    try {
      const qty = Number(customImportQty[cand.candidate_sku] || cand.suggested_import_qty || 60);
      const whId = Number(customImportWh[cand.candidate_sku] || cand.recommended_warehouse_id || invData?.warehouses?.[0]?.id || 0) || null;
      const res = await apiFetch('/api/recommendations/new-imports/import', {
        method: 'POST',
        body: JSON.stringify({
          sku: cand.candidate_sku,
          name: cand.name,
          category: cand.category,
          unit: cand.unit,
          unit_price: cand.unit_price,
          weight_kg: cand.weight_kg,
          min_stock: cand.min_stock,
          max_stock: cand.max_stock,
          initial_quantity: qty,
          warehouse_id: whId,
          confidence_score: cand.confidence_score,
        }),
      });
      showToast(res.message);
      await load();
      await loadNewImports();
      if (typeof onRefreshHeader === 'function') onRefreshHeader();
    } catch (err) {
      showToast(err.message, 'error');
    } finally {
      setImportingCandidate(null);
    }
  };

  const addSku = async (e) => {
    e.preventDefault();
    try {
      const r = await apiFetch('/api/inventory/products', { method: 'POST', body: JSON.stringify(skuForm) });
      showToast(r.message);
      setSkuForm({ ...skuForm, sku: '', name: '' });
      load();
    } catch (err) { showToast(err.message, 'error'); }
  };

  const removeSku = async (id) => {
    try {
      const r = await apiFetch(`/api/inventory/products/${id}`, { method: 'DELETE' });
      showToast(r.message);
      load();
    } catch (err) { showToast(err.message, 'error'); }
  };

  const addWarehouse = async (e) => {
    e.preventDefault();
    try {
      // Ensure lat/lng are included if available
      const payload = { ...whForm };
      if (whForm.lat != null && whForm.lng != null) {
        payload.lat = whForm.lat;
        payload.lng = whForm.lng;
      }
      const r = await apiFetch('/api/inventory/warehouses', { method: 'POST', body: JSON.stringify(payload) });
      showToast(r.message);
      setWhForm({ name: '', code: '', address: '', capacity_m3: 2500, lat: null, lng: null });
      load();
    } catch (err) { showToast(err.message, 'error'); }
  };

  const submitTx = async (e) => {
    e.preventDefault();
    try {
      const r = await apiFetch('/api/inventory/transactions', { method: 'POST', body: JSON.stringify(txForm) });
      showToast(r.message);
      load();
      onRefreshHeader();
    } catch (err) { showToast(err.message, 'error'); }
  };

  if (!invData) return <div className="p-8 text-xs text-text-sub">⏳ Đang tải dữ liệu kho...</div>;

  const stockRows = invData.inventory || [];
  const pagedStock = stockRows.slice((page - 1) * 8, page * 8);

  return (
    <div className="space-y-5">
      <div className="flex flex-wrap gap-2 border-b border-border-light pb-2">
        {[
          { id: 'stock', label: '📦 Tồn kho hiện hữu' },
          { id: 'ai_new_imports', label: `✨ AI Đề xuất Nhập Hàng Mới (${newImports?.recommendations?.length || 0})` },
          { id: 'warehouses', label: '🏭 Kho bãi' },
          { id: 'skus', label: '🏷️ Danh mục SKU' },
          { id: 'tx', label: '🔄 Nhập / Xuất / Kiểm kê / Điều chuyển' },
          { id: 'history', label: '📜 Lịch sử giao dịch' }
        ].map((t) => (
          <button key={t.id} onClick={() => setTab(t.id)} className={`px-4 py-2 rounded-xl text-xs font-bold ${tab === t.id ? 'bg-brand-600 text-white' : 'text-text-sub hover:bg-canvas'}`}>{t.label}</button>
        ))}
      </div>

      {tab === 'ai_new_imports' && (
        <div className="bg-white p-6 rounded-3xl border border-emerald-200 shadow-sm space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-sky-100 pb-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-1 rounded-full bg-emerald-100 text-brand-700 font-extrabold text-[11px]">HISTORICAL DATA AI</span>
                <h4 className="font-extrabold text-base text-slate-800 m-0">
                  🚀 Đề xuất Nhập Mua Loại Hàng Hóa Mới từ Dữ liệu Lịch sử & Ảnh Tổng Quát
                </h4>
              </div>
              <p className="text-xs text-text-sub mt-1">
                AI phân tích lịch sử đơn hàng, tốc độ luân chuyển tồn kho và danh mục nhà cung cấp để gợi ý mở rộng các mặt hàng mới có biên lợi nhuận cao.
              </p>
            </div>
            {newImports?.summary && (
              <div className="flex flex-wrap gap-2 text-xs">
                <div className="px-3.5 py-2 rounded-2xl bg-sky-50 border border-sky-100">
                  <span className="text-slate-500">SKU hiện có: </span>
                  <strong className="font-mono text-slate-800">{newImports.summary.existing_sku_count || 0}</strong>
                </div>
                <div className="px-3.5 py-2 rounded-2xl bg-emerald-50 border border-emerald-200">
                  <span className="text-slate-500">Dữ liệu đơn cũ đã quét: </span>
                  <strong className="font-mono text-brand-700">{newImports.summary.historical_order_touches || 0} đơn ({newImports.summary.historical_units_sold || 0} đv)</strong>
                </div>
              </div>
            )}
          </div>

          {!newImports ? (
            <div className="p-6 text-xs text-text-sub">⏳ Đang phân tích dữ liệu lịch sử...</div>
          ) : (newImports.recommendations || []).length === 0 ? (
            <div className="p-6 text-xs text-emerald-700 bg-emerald-50 rounded-2xl">
              ✅ Tuyệt vời! Danh mục kho của bạn đã bao phủ toàn bộ các mặt hàng mới được AI đề xuất.
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              {newImports.recommendations.map((cand) => {
                const qtyVal = customImportQty[cand.candidate_sku] ?? cand.suggested_import_qty;
                const whVal = customImportWh[cand.candidate_sku] ?? (cand.recommended_warehouse_id || invData.warehouses[0]?.id || '');
                return (
                  <div key={cand.candidate_sku} className="rounded-3xl border border-sky-100 hover:border-emerald-300 bg-gradient-to-b from-white to-sky-50/40 p-4 flex flex-col justify-between gap-3.5 shadow-sm hover:shadow-md transition">
                    <div className="space-y-3">
                      <div className="relative rounded-2xl overflow-hidden border border-sky-100 bg-slate-100 h-40">
                        <img
                          src={resolveProductImg(cand.image_url, cand.name, cand.category, cand.candidate_sku)}
                          onError={(e) => { e.currentTarget.onerror = null; e.currentTarget.src = buildFallbackProductSvg(cand.name, cand.category, cand.candidate_sku); }}
                          alt={cand.name}
                          className="w-full h-full object-cover"
                        />
                        <span className="absolute top-2.5 left-2.5 px-2.5 py-1 rounded-full bg-slate-900/80 text-white font-mono font-bold text-[10px]">
                          {cand.candidate_sku} · {cand.category}
                        </span>
                        <span className="absolute top-2.5 right-2.5 px-2.5 py-1 rounded-full bg-emerald-600 text-white font-extrabold text-[10px] shadow">
                          🎯 {cand.confidence_score}% Match
                        </span>
                      </div>

                      <div>
                        <h5 className="font-extrabold text-sm text-slate-800 leading-snug">{cand.name}</h5>
                        <div className="text-[11px] text-slate-500 mt-0.5">
                          NCC gợi ý: <strong className="text-slate-700">{cand.supplier_name}</strong> · KL: {cand.weight_kg}kg/{cand.unit}
                        </div>
                        <div className="flex flex-wrap gap-1.5 mt-2">
                          {(cand.highlight_tags || []).map((tg, idx) => (
                            <span key={idx} className="px-2 py-0.5 rounded-full bg-amber-50 border border-amber-200 text-amber-800 font-semibold text-[10px]">
                              ★ {tg}
                            </span>
                          ))}
                        </div>
                      </div>

                      <div className="rounded-2xl bg-emerald-50/80 border border-emerald-100 p-3 text-xs text-slate-700 space-y-1">
                        <div className="font-bold text-brand-700">📌 Phân tích từ dữ liệu cũ:</div>
                        <p className="text-[11px] leading-relaxed">{cand.reason_vi}</p>
                        <p className="text-[10px] text-slate-500 italic pt-1">{cand.storage_note}</p>
                      </div>

                      <div className="grid grid-cols-3 gap-2 text-[11px] bg-white p-2.5 rounded-2xl border border-sky-100 text-center">
                        <div>
                          <span className="text-slate-400 block text-[10px]">Đơn giá nhập</span>
                          <strong className="font-mono text-slate-800">{fmtVnd(cand.unit_price)}</strong>
                        </div>
                        <div>
                          <span className="text-slate-400 block text-[10px]">Biên lợi nhuận</span>
                          <strong className="font-mono text-brand-700">+{cand.expected_margin_pct}%</strong>
                        </div>
                        <div>
                          <span className="text-slate-400 block text-[10px]">Lãi dự kiến</span>
                          <strong className="font-mono text-emerald-600">+{fmtVnd(Math.round(qtyVal * cand.unit_price * (cand.expected_margin_pct / 100)))}</strong>
                        </div>
                      </div>

                      <div className="grid grid-cols-2 gap-2 text-xs pt-1">
                        <div>
                          <label className="text-[10px] font-bold text-slate-500 block mb-1">Số lượng nhập ({cand.unit})</label>
                          <input
                            type="number"
                            min="1"
                            value={qtyVal}
                            onChange={(e) => setCustomImportQty({ ...customImportQty, [cand.candidate_sku]: Number(e.target.value) })}
                            className="w-full px-3 py-2 rounded-xl border border-sky-200 bg-white font-mono font-bold"
                          />
                        </div>
                        <div>
                          <label className="text-[10px] font-bold text-slate-500 block mb-1">Kho nhận hàng</label>
                          <select
                            value={whVal}
                            onChange={(e) => setCustomImportWh({ ...customImportWh, [cand.candidate_sku]: Number(e.target.value) })}
                            className="w-full px-2.5 py-2 rounded-xl border border-sky-200 bg-white text-[11px]"
                          >
                            {invData.warehouses.length === 0 ? (
                              <option value="">Tự tạo Kho Trung Tâm</option>
                            ) : (
                              invData.warehouses.map((w) => <option key={w.id} value={w.id}>{w.name}</option>)
                            )}
                          </select>
                        </div>
                      </div>
                    </div>

                    <button
                      type="button"
                      disabled={importingCandidate === cand.candidate_sku}
                      onClick={() => handleApproveNewProductImport(cand)}
                      className="w-full py-2.5 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 hover:from-brand-700 hover:to-emerald-600 text-white font-bold text-xs shadow-md shadow-brand-500/20 disabled:opacity-50 transition"
                    >
                      {importingCandidate === cand.candidate_sku
                        ? '⏳ Đang khởi tạo SKU & Nhập kho...'
                        : `📥 Duyệt Nhập Kho (${qtyVal} ${cand.unit} · ${fmtVnd(qtyVal * cand.unit_price)})`}
                    </button>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {tab === 'stock' && (
        <div className="bg-white p-5 rounded-2xl border border-border-light shadow-sm space-y-4">
          <div className="flex flex-wrap gap-3">
            <select value={whFilter} onChange={(e) => { setWhFilter(e.target.value); setPage(1); }} className="text-xs px-3 py-2 rounded-xl border border-border-light bg-canvas">
              <option value="">Tất cả các kho ({invData.warehouses.length})</option>
              {invData.warehouses.map((w) => <option key={w.id} value={w.id}>{w.name}</option>)}
            </select>
            <input value={search} onChange={(e) => { setSearch(e.target.value); setPage(1); }} placeholder="Tìm mã SKU hoặc tên sản phẩm..." className="text-xs px-3 py-2 rounded-xl border border-border-light bg-canvas flex-1 min-w-[220px]" />
          </div>
          {pagedStock.length === 0 ? <EmptyState /> : (
            <div className="overflow-x-auto">
              <table className="w-full text-xs text-left">
                <thead className="bg-canvas text-text-sub uppercase text-[11px]">
                  <tr><th className="p-3">Ảnh</th><th className="p-3">Kho hàng</th><th className="p-3">SKU</th><th className="p-3">Sản phẩm</th><th className="p-3">Tồn kho</th><th className="p-3">Safety Stock</th><th className="p-3">Trạng thái</th></tr>
                </thead>
                <tbody>
                  {pagedStock.map((r) => {
                    const low = r.quantity <= r.safety_stock;
                    return (
                      <tr key={r.id} className="border-t border-border-light hover:bg-slate-50">
                        <td className="p-2.5">
                          <img
                            src={resolveProductImg(r.image_url, r.product_name, r.category, r.sku)}
                            onError={(e) => { e.currentTarget.onerror = null; e.currentTarget.src = buildFallbackProductSvg(r.product_name, r.category, r.sku); }}
                            alt={r.product_name}
                            className="w-14 h-10 rounded-lg object-cover border border-sky-100"
                          />
                        </td>
                        <td className="p-3 font-medium">{r.warehouse_name}</td>
                        <td className="p-3 font-mono font-bold text-brand-700">{r.sku}</td>
                        <td className="p-3">{r.product_name}</td>
                        <td className="p-3 font-mono font-bold">{r.quantity} {r.unit}</td>
                        <td className="p-3 font-mono">{r.safety_stock}</td>
                        <td className="p-3"><span className={`px-2 py-0.5 rounded-full font-bold text-[10px] ${low ? 'bg-amber-100 text-amber-800' : 'bg-emerald-50 text-brand-700'}`}>{low ? '⚠️ Cần nhập' : 'An toàn'}</span></td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          )}
          <PaginationBar total={stockRows.length} page={page} pageSize={8} onPage={setPage} />
        </div>
      )}

      {tab === 'warehouses' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
          <div className="lg:col-span-7 space-y-3">
            {invData.warehouses.map((w) => (
              <div key={w.id} className="eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm flex justify-between items-center">
                <div>
                  <div className="font-bold text-sm text-text-main">{w.name} <span className="text-[11px] font-mono bg-sky-50 border border-sky-100 px-2 py-0.5 rounded ml-1">{w.code}</span></div>
                  <div className="text-xs text-text-sub mt-1">{w.address}</div>
                </div>
                <div className="text-right text-xs"><div className="font-bold text-brand-600">{w.capacity_m3} m³</div><div className="text-text-sub">Lấp đầy: {w.current_utilization_pct}%</div></div>
              </div>
            ))}
          </div>
          <form onSubmit={addWarehouse} className="lg:col-span-5 eco-card-glow bg-white p-6 rounded-3xl border border-sky-100 shadow-sm space-y-3 text-xs h-fit">
            <h4 className="font-extrabold text-sm m-0">➕ Thêm kho mới</h4>
            <input value={whForm.name} onChange={(e) => setWhForm({ ...whForm, name: e.target.value })} placeholder="Tên kho *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
            <input value={whForm.code} onChange={(e) => setWhForm({ ...whForm, code: e.target.value })} placeholder="Mã kho (VD: WH-Q7-01) *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
            <input value={whForm.address} onChange={(e) => setWhForm({ ...whForm, address: e.target.value })} placeholder="Địa chỉ *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
            <WarehouseMap address={whForm.address} onLocationChange={(lat, lng) => setWhForm(prev => ({ ...prev, lat, lng }))} />
            <input type="number" value={whForm.capacity_m3} onChange={(e) => setWhForm({ ...whForm, capacity_m3: Number(e.target.value) })} placeholder="Sức chứa m³" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" />
            <button type="submit" className="w-full py-2.5 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 text-white font-bold shadow-md shadow-brand-500/20">Lưu kho mới</button>
          </form>
        </div>
      )}

      {tab === 'skus' && (
        <InventorySkuPanel
          products={invData.products}
          skuForm={skuForm}
          setSkuForm={setSkuForm}
          onAddSku={addSku}
          onDeleteSku={removeSku}
          onReload={load}
          showToast={showToast}
        />
      )}

      {tab === 'tx' && (
        <form onSubmit={submitTx} className="max-w-xl eco-card-glow bg-white p-5 sm:p-6 rounded-3xl border border-sky-100 shadow-sm space-y-3 text-xs">
          <h4 className="font-extrabold text-sm m-0">Thực hiện Giao dịch Kho (Đồng bộ TiDB Cloud)</h4>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <select value={txForm.trans_type} onChange={(e) => setTxForm({ ...txForm, trans_type: e.target.value })} className="px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 font-bold">
              <option value="IN">Nhập kho (IN)</option>
              <option value="OUT">Xuất kho (OUT)</option>
              <option value="ADJUST">Kiểm kê thực tế (ADJUST)</option>
              <option value="TRANSFER">Điều chuyển giữa 2 kho (TRANSFER)</option>
            </select>
            <select value={txForm.product_id} onChange={(e) => setTxForm({ ...txForm, product_id: Number(e.target.value) })} className="px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
              {invData.products.map((p) => <option key={p.id} value={p.id}>{p.sku} - {p.name}</option>)}
            </select>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <select value={txForm.warehouse_id} onChange={(e) => setTxForm({ ...txForm, warehouse_id: Number(e.target.value) })} className="px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
              {invData.warehouses.map((w) => <option key={w.id} value={w.id}>Kho: {w.name}</option>)}
            </select>
            {txForm.trans_type === 'TRANSFER' && (
              <select value={txForm.to_warehouse_id} onChange={(e) => setTxForm({ ...txForm, to_warehouse_id: Number(e.target.value) })} className="px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
                {invData.warehouses.map((w) => <option key={w.id} value={w.id}>Đến: {w.name}</option>)}
              </select>
            )}
          </div>
          <input type="number" value={txForm.quantity} onChange={(e) => setTxForm({ ...txForm, quantity: Number(e.target.value) })} placeholder="Số lượng" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70" />
          <input value={txForm.note} onChange={(e) => setTxForm({ ...txForm, note: e.target.value })} placeholder="Ghi chú chứng từ" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70" />
          <button type="submit" className="w-full py-2.5 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 text-white font-bold shadow-md shadow-brand-500/20">Xác nhận giao dịch</button>
        </form>
      )}

      {tab === 'history' && (
        <div className="eco-card-glow bg-white p-6 rounded-3xl border border-sky-100 shadow-sm overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="bg-sky-50/70 text-text-sub"><tr><th className="p-2.5">Thời gian</th><th className="p-2.5">Loại</th><th className="p-2.5">SKU</th><th className="p-2.5">Kho</th><th className="p-2.5">SL</th><th className="p-2.5">Ghi chú</th></tr></thead>
            <tbody>
              {invData.transactions.map((t) => (
                <tr key={t.id} className="border-t border-sky-100/80 hover:bg-emerald-50/30 transition">
                  <td className="p-2.5 text-slate-500">{t.created_at}</td>
                  <td className="p-2.5 font-bold">{t.transaction_type}</td>
                  <td className="p-2.5 font-mono">{t.sku}</td>
                  <td className="p-2.5">{t.warehouse_name}</td>
                  <td className="p-2.5 font-bold">{t.quantity}</td>
                  <td className="p-2.5">{t.note}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

function InventorySkuPanel({ products, skuForm, setSkuForm, onAddSku, onDeleteSku, onReload, showToast }) {
  const [editing, setEditing] = useState(null);
  const [confirmTarget, setConfirmTarget] = useState(null);
  const [saving, setSaving] = useState(false);

  const saveEdit = async (e) => {
    e.preventDefault();
    if (!editing) return;
    setSaving(true);
    try {
      const r = await apiFetch(`/api/inventory/products/${editing.id}`, {
        method: 'PUT',
        body: JSON.stringify({
          name: editing.name,
          category: editing.category || 'Đồ uống',
          unit: editing.unit || 'Thùng',
          unit_price: Number(editing.unit_price),
          weight_kg: Number(editing.weight_kg),
          min_stock: Number(editing.min_stock || 40),
          max_stock: Number(editing.max_stock || 300),
        }),
      });
      showToast(r.message);
      setEditing(null);
      await onReload();
    } catch (err) {
      showToast(err.message, 'error');
    } finally {
      setSaving(false);
    }
  };

  return (
    <>
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <div className="lg:col-span-8 eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="bg-sky-50/70 text-text-sub">
              <tr>
                <th className="p-2.5">Ảnh</th>
                <th className="p-2.5">SKU</th>
                <th className="p-2.5">Tên sản phẩm</th>
                <th className="p-2.5">Danh mục</th>
                <th className="p-2.5">Giá</th>
                <th className="p-2.5">Tổng tồn</th>
                <th className="p-2.5 text-right">Thao tác</th>
              </tr>
            </thead>
            <tbody>
              {products.map((p) => (
                <tr key={p.id} className="border-t border-sky-100/80 hover:bg-emerald-50/30 transition">
                  <td className="p-2">
                    <img
                      src={resolveProductImg(p.image_url, p.name, p.category, p.sku)}
                      onError={(e) => { e.currentTarget.onerror = null; e.currentTarget.src = buildFallbackProductSvg(p.name, p.category, p.sku); }}
                      alt={p.name}
                      className="w-14 h-10 rounded-lg object-cover border border-sky-100"
                    />
                  </td>
                  <td className="p-2.5 font-mono font-bold text-brand-700">{p.sku}</td>
                  <td className="p-2.5 font-semibold">{p.name}</td>
                  <td className="p-2.5 text-slate-500">{p.category}</td>
                  <td className="p-2.5 font-mono">{fmtVnd(p.unit_price)}</td>
                  <td className="p-2.5 font-bold text-brand-600">{p.total_stock} {p.unit}</td>
                  <td className="p-2.5 text-right space-x-2 whitespace-nowrap">
                    <button onClick={() => setEditing({ ...p })} className="text-brand-600 hover:underline font-bold">Sửa</button>
                    <button onClick={() => setConfirmTarget(p)} className="text-red-500 hover:underline font-bold">Xóa</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <form onSubmit={onAddSku} className="lg:col-span-4 eco-card-glow bg-white p-6 rounded-3xl border border-sky-100 shadow-sm space-y-2.5 text-xs h-fit">
          <h4 className="font-extrabold text-sm m-0">➕ Thêm sản phẩm SKU</h4>
          <input value={skuForm.sku} onChange={(e) => setSkuForm({ ...skuForm, sku: e.target.value })} placeholder="Mã SKU *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
          <input value={skuForm.name} onChange={(e) => setSkuForm({ ...skuForm, name: e.target.value })} placeholder="Tên sản phẩm *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <input value={skuForm.category} onChange={(e) => setSkuForm({ ...skuForm, category: e.target.value })} placeholder="Danh mục" className="px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
            <input value={skuForm.unit} onChange={(e) => setSkuForm({ ...skuForm, unit: e.target.value })} placeholder="Đơn vị" className="px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <input type="number" value={skuForm.unit_price} onChange={(e) => setSkuForm({ ...skuForm, unit_price: Number(e.target.value) })} placeholder="Đơn giá" className="px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
            <input type="number" step="0.5" value={skuForm.weight_kg} onChange={(e) => setSkuForm({ ...skuForm, weight_kg: Number(e.target.value) })} placeholder="KL (kg)" className="px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
          </div>
          <button type="submit" className="w-full py-2.5 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 text-white font-bold shadow-md shadow-brand-500/20">Lưu SKU mới</button>
        </form>
      </div>

      <ModalShell open={!!editing} title={`✏️ Chỉnh sửa SKU ${editing?.sku || ''}`} onClose={() => setEditing(null)}>
        {editing && (
          <form onSubmit={saveEdit} className="space-y-3 text-xs">
            <div>
              <label className="font-bold text-slate-600 block mb-1">Tên sản phẩm *</label>
              <input value={editing.name} onChange={(e) => setEditing({ ...editing, name: e.target.value })} className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50" required />
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="font-bold text-slate-600 block mb-1">Danh mục</label>
                <input value={editing.category || ''} onChange={(e) => setEditing({ ...editing, category: e.target.value })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" />
              </div>
              <div>
                <label className="font-bold text-slate-600 block mb-1">Đơn vị tính</label>
                <input value={editing.unit || ''} onChange={(e) => setEditing({ ...editing, unit: e.target.value })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" />
              </div>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="font-bold text-slate-600 block mb-1">Đơn giá (VNĐ)</label>
                <input type="number" value={editing.unit_price} onChange={(e) => setEditing({ ...editing, unit_price: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" required />
              </div>
              <div>
                <label className="font-bold text-slate-600 block mb-1">Khối lượng (kg)</label>
                <input type="number" step="0.5" value={editing.weight_kg} onChange={(e) => setEditing({ ...editing, weight_kg: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" required />
              </div>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="font-bold text-slate-600 block mb-1">Tồn tối thiểu (Min)</label>
                <input type="number" value={editing.min_stock ?? 40} onChange={(e) => setEditing({ ...editing, min_stock: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" />
              </div>
              <div>
                <label className="font-bold text-slate-600 block mb-1">Tồn tối đa (Max)</label>
                <input type="number" value={editing.max_stock ?? 300} onChange={(e) => setEditing({ ...editing, max_stock: Number(e.target.value) })} className="w-full px-3.5 py-2 rounded-xl border border-sky-200 bg-slate-50" />
              </div>
            </div>
            <div className="flex justify-end gap-2 pt-2">
              <button type="button" onClick={() => setEditing(null)} className="px-4 py-2 rounded-full border border-slate-300 font-bold text-slate-600">Hủy</button>
              <button type="submit" disabled={saving} className="px-5 py-2 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 text-white font-bold">
                {saving ? 'Đang lưu...' : '💾 Lưu thay đổi'}
              </button>
            </div>
          </form>
        )}
      </ModalShell>

      <ConfirmModal
        open={!!confirmTarget}
        title="Xác nhận xóa SKU"
        message={`Bạn có chắc muốn xóa sản phẩm "${confirmTarget?.sku} - ${confirmTarget?.name}"? Thao tác này cũng xóa dữ liệu tồn kho liên quan.`}
        confirmText="Xóa SKU"
        onCancel={() => setConfirmTarget(null)}
        onConfirm={async () => {
          const id = confirmTarget.id;
          setConfirmTarget(null);
          await onDeleteSku(id);
        }}
      />
    </>
  );
}

Object.assign(window, { InventoryView });
