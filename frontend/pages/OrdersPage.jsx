const { useState, useEffect, useRef, useMemo } = React;

// ==================== 7. ORDERS VIEW (MODULE 07) ====================
function OrdersView({ user, showToast, onRefreshHeader }) {
  const [data, setData] = useState(null);
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [provFilter, setProvFilter] = useState('ALL');
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [detailModal, setDetailModal] = useState(null);
  const [newOrder, setNewOrder] = useState({ order_code: '', customer_id: '', warehouse_id: '', product_id: '', quantity: 10, time_window_start: '08:00', time_window_end: '11:30', shipping_fee: 180000 });

  const [customerRecommendations, setCustomerRecommendations] = useState(null);
  const [crossSell, setCrossSell] = useState(null);
  const [newImportsData, setNewImportsData] = useState(null);
  const [importingSku, setImportingSku] = useState(null);
  const { customer_id: customerId, product_id: productId } = newOrder;
  const canApply = ['Admin', 'Manager', 'Dispatcher'].includes(user?.role);

  const loadNewImportRecommendations = async () => {
    try {
      const res = await apiFetch('/api/recommendations/new-imports');
      setNewImportsData(res);
    } catch (err) {
      setNewImportsData({ summary: {}, recommendations: [], error: err.message });
    }
  };

  useEffect(() => {
    loadNewImportRecommendations();
  }, []);

  const handleImportNewProduct = async (cand) => {
    if (!canApply || importingSku) return;
    setImportingSku(cand.candidate_sku);
    try {
      const targetWhId = newOrder.warehouse_id || cand.recommended_warehouse_id || data?.warehouses?.[0]?.id || null;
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
          initial_quantity: cand.suggested_import_qty,
          warehouse_id: targetWhId ? Number(targetWhId) : null,
          confidence_score: cand.confidence_score,
        }),
      });
      showToast(res.message);
      await load();
      await loadNewImportRecommendations();
      if (res.imported_product?.product_id) {
        setNewOrder((prev) => ({
          ...prev,
          product_id: res.imported_product.product_id,
          warehouse_id: res.imported_product.warehouse_id || prev.warehouse_id,
          quantity: Math.min(20, res.imported_product.initial_quantity || 10),
        }));
      }
      if (typeof onRefreshHeader === 'function') onRefreshHeader();
    } catch (err) {
      showToast(err.message, 'error');
    } finally {
      setImportingSku(null);
    }
  };

  useEffect(() => {
    if (!customerId) return;
    const request = new AbortController();
    apiFetch(`/api/recommendations/customer/${customerId}`, { signal: request.signal })
      .then(({ recommendations }) => {
        if (!request.signal.aborted) setCustomerRecommendations({ customerId, items: recommendations || [] });
      })
      .catch((error) => {
        if (!request.signal.aborted) setCustomerRecommendations({ customerId, error: error.message });
      });
    return () => request.abort();
  }, [customerId]);

  useEffect(() => {
    if (!customerId || !productId) return;
    const request = new AbortController();
    apiFetch(`/api/recommendations/cross-sell?product_id=${productId}&customer_id=${customerId}`, { signal: request.signal })
      .then(({ recommendations }) => {
        if (!request.signal.aborted) setCrossSell({ customerId, productId, items: recommendations || [] });
      })
      .catch((error) => {
        if (!request.signal.aborted) setCrossSell({ customerId, productId, error: error.message });
      });
    return () => request.abort();
  }, [customerId, productId]);

  const handleApplyRecommendation = (item) => {
    setNewOrder((order) => ({
      ...order,
      product_id: item.product_id,
      quantity: item.suggested_quantity,
      warehouse_id: item.recommended_warehouse_id,
    }));
    apiFetch('/api/recommendations/feedback', {
      method: 'POST',
      body: JSON.stringify({
        customer_id: customerId,
        product_id: item.product_id,
        suggested_quantity: item.suggested_quantity,
        algorithm_type: item.algorithm_type,
        confidence_score: item.confidence_score,
      }),
    }).catch((error) => showToast(error.message, 'error'));
  };

  const load = async () => {
    try {
      const qs = new URLSearchParams({ status: statusFilter, province: provFilter, search });
      const d = await apiFetch(`/api/orders?${qs.toString()}`);
      setData(d);
      setNewOrder((order) => ({
        ...order,
        order_code: order.order_code || `ORD-2026-${String((d.stats?.total || 28) + 1).padStart(3, '0')}`,
        customer_id: order.customer_id || d.customers[0]?.id || '',
        warehouse_id: order.warehouse_id || d.warehouses[0]?.id || '',
        product_id: order.product_id || d.products[0]?.id || '',
      }));
    } catch (err) { showToast(err.message, 'error'); }
  };

  useEffect(() => { load(); }, [statusFilter, provFilter, search]);

  const openDetail = async (id) => {
    try {
      const d = await apiFetch(`/api/orders/${id}`);
      setDetailModal(d);
    } catch (err) { showToast(err.message, 'error'); }
  };

  const changeStatus = async (id, st) => {
    try {
      const r = await apiFetch(`/api/orders/${id}/status`, { method: 'PATCH', body: JSON.stringify({ status: st }) });
      showToast(r.message);
      load();
    } catch (err) { showToast(err.message, 'error'); }
  };

  const removeOrder = async (id) => {
    try {
      const r = await apiFetch(`/api/orders/${id}`, { method: 'DELETE' });
      showToast(r.message);
      load();
      onRefreshHeader();
    } catch (err) { showToast(err.message, 'error'); }
  };

  const submitCreate = async (e) => {
    e.preventDefault();
    try {
      const r = await apiFetch('/api/orders', { method: 'POST', body: JSON.stringify(newOrder) });
      showToast(r.message);
      setNewOrder({ ...newOrder, order_code: '' });
      load();
      onRefreshHeader();
    } catch (err) { showToast(err.message, 'error'); }
  };

  if (!data) return <div className="p-8 text-xs text-text-sub">⏳ Đang tải danh sách đơn hàng...</div>;
  const paged = (data.orders || []).slice((page - 1) * 8, page * 8);

  return (
    <div className="space-y-5">
      <ModalShell open={!!detailModal} title={`Chi tiết Đơn ${detailModal?.order_code || ''}`} onClose={() => setDetailModal(null)} maxWidth="max-w-lg">
        {detailModal && (
          <div className="space-y-4">
            <div className="text-xs space-y-1.5 text-slate-700">
              <div><strong>Khách hàng:</strong> {detailModal.customer_name} ({detailModal.customer_phone})</div>
              <div><strong>Địa chỉ giao:</strong> {detailModal.delivery_address} — {detailModal.district}, {detailModal.province}</div>
              <div><strong>Kho xuất:</strong> {detailModal.warehouse_name} | <strong>Giờ nhận:</strong> {detailModal.time_window_start} – {detailModal.time_window_end}</div>
              <div><strong>Tổng khối lượng:</strong> {detailModal.total_weight_kg} kg | <strong>Tổng tiền:</strong> {fmtVnd(detailModal.total_amount)}</div>
            </div>
            <div className="bg-sky-50/70 border border-sky-100 p-3.5 rounded-2xl text-xs">
              <strong className="block mb-2">Danh sách sản phẩm (`order_items`):</strong>
              {detailModal.items?.length ? detailModal.items.map((it) => (
                <div key={it.id} className="flex justify-between py-1.5 border-b border-sky-100 last:border-0">
                  <span>{it.sku} - {it.product_name} (x{it.quantity})</span>
                  <span className="font-mono font-bold">{fmtVnd(it.unit_price * it.quantity)}</span>
                </div>
              )) : <span>Không có dòng sản phẩm chi tiết.</span>}
            </div>
          </div>
        )}
      </ModalShell>

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm"><div className="text-xs text-text-sub">Tổng đơn hàng</div><div className="font-mono text-2xl font-extrabold">{data.stats.total}</div></div>
        <div className="eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm"><div className="text-xs text-text-sub">Chờ xử lý</div><div className="font-mono text-2xl font-extrabold text-amber-600">{data.stats.pending + data.stats.processing}</div></div>
        <div className="eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm"><div className="text-xs text-text-sub">Đang giao</div><div className="font-mono text-2xl font-extrabold text-blue-600">{data.stats.shipping}</div></div>
        <div className="eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm"><div className="text-xs text-text-sub">Hoàn thành</div><div className="font-mono text-2xl font-extrabold text-brand-600">{data.stats.completed}</div></div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <OrdersTableCard
          search={search}
          setSearch={setSearch}
          statusFilter={statusFilter}
          setStatusFilter={setStatusFilter}
          provFilter={provFilter}
          setProvFilter={setProvFilter}
          setPage={setPage}
          page={page}
          paged={paged}
          totalOrders={data.orders.length}
          openDetail={openDetail}
          changeStatus={changeStatus}
          removeOrder={removeOrder}
        />

        <form onSubmit={submitCreate} className="lg:col-span-4 eco-card-glow bg-white p-6 rounded-3xl border border-sky-100 shadow-sm space-y-3 text-xs h-fit">
          <h4 className="font-extrabold text-sm m-0">➕ Tạo Đơn Hàng Mới (Trừ Kho)</h4>
          <input value={newOrder.order_code} onChange={(e) => setNewOrder({ ...newOrder, order_code: e.target.value })} placeholder="Mã đơn *" className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" required />
          <select aria-label="Khách hàng" required value={newOrder.customer_id} onChange={(e) => setNewOrder({ ...newOrder, customer_id: Number(e.target.value) })} className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
            {data.customers.map((c) => <option key={c.id} value={c.id}>{c.name} ({c.district})</option>)}
          </select>
          {customerId && (
            <section className="space-y-2 rounded-2xl border border-emerald-200 bg-emerald-50/80 p-3" aria-live="polite">
              <div className="flex items-center justify-between">
                <h5 className="font-extrabold text-brand-700">✨ AI Đề xuất Hàng hóa từ Lịch sử Đơn cũ</h5>
                <span className="text-[10px] font-bold text-emerald-700 bg-white px-2 py-0.5 rounded-full border border-emerald-200">Lịch sử Đặt hàng</span>
              </div>
              {customerRecommendations?.customerId !== customerId ? <p>Đang tải đề xuất…</p> :
                customerRecommendations.error ? <p className="text-red-700">{customerRecommendations.error}</p> :
                customerRecommendations.items.length === 0 ? <p>Chưa có đề xuất cho khách hàng này.</p> :
                customerRecommendations.items.map((item) => (
                  <div key={item.product_id} className="rounded-xl border border-emerald-200 bg-white p-2.5 flex gap-3 items-start shadow-sm">
                    <img
                      src={window.resolveProductImg ? window.resolveProductImg(item.image_url, item.name, item.category, item.sku) : item.image_url}
                      onError={(e) => { if (window.buildFallbackProductSvg) { e.currentTarget.onerror = null; e.currentTarget.src = window.buildFallbackProductSvg(item.name, item.category, item.sku); } }}
                      alt={item.name}
                      className="w-16 h-14 rounded-lg object-cover border border-sky-100 shrink-0 bg-slate-50"
                    />
                    <div className="flex-1 min-w-0 space-y-1">
                      <p className="font-bold text-slate-800 truncate">{item.sku} · {item.name}</p>
                      <div className="flex flex-wrap items-center gap-1.5 text-[11px]">
                        <span className="font-semibold text-brand-700">Đề xuất: {item.suggested_quantity} {item.unit}</span>
                        {item.unit_price > 0 && <span className="text-slate-500">· {fmtVnd(item.unit_price)}/{item.unit}</span>}
                      </div>
                      <div className="flex flex-wrap items-center gap-1.5">
                        <span className="inline-block rounded-full bg-sky-100 px-2 py-0.5 text-[10px] font-bold text-sky-900">
                          {item.reorder_due ? '⏰ Sắp đến kỳ đặt lại' : `${item.confidence_score}% Match`}
                        </span>
                        {item.category && (
                          <span className="inline-block rounded-full bg-slate-100 px-2 py-0.5 text-[10px] font-semibold text-slate-600">
                            {item.category}
                          </span>
                        )}
                      </div>
                      <p className="text-[11px] text-slate-600">{item.reason_vi}</p>
                      {canApply && (
                        <button
                          type="button"
                          aria-label={`Áp dụng ${item.sku}`}
                          onClick={() => handleApplyRecommendation(item)}
                          disabled={!item.recommended_warehouse_id}
                          className="mt-1 min-h-8 rounded-lg bg-brand-600 hover:bg-brand-700 px-3 py-1 font-bold text-white disabled:opacity-50 transition"
                        >
                          {item.recommended_warehouse_id ? '✓ Áp dụng vào đơn' : 'Kho không đủ tồn'}
                        </button>
                      )}
                    </div>
                  </div>
                ))}
            </section>
          )}
          <select aria-label="Kho xuất" required value={newOrder.warehouse_id} onChange={(e) => setNewOrder({ ...newOrder, warehouse_id: Number(e.target.value) })} className="w-full px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
            {data.warehouses.map((w) => <option key={w.id} value={w.id}>Xuất từ: {w.name}</option>)}
          </select>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
            <select aria-label="Sản phẩm" required value={newOrder.product_id} onChange={(e) => setNewOrder({ ...newOrder, product_id: Number(e.target.value) })} className="sm:col-span-2 px-3 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
              {data.products.map((p) => <option key={p.id} value={p.id}>{p.sku} - {p.name}</option>)}
            </select>
            <input type="number" min="1" aria-label="Số lượng" required value={newOrder.quantity} onChange={(e) => setNewOrder({ ...newOrder, quantity: Number(e.target.value) })} className="px-3 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70" placeholder="SL" />
          </div>
          {crossSell?.customerId === customerId && crossSell.productId === productId && (
            <div className="space-y-2" aria-live="polite">
              {crossSell.error && <p className="text-red-700">{crossSell.error}</p>}
              {!!crossSell.items?.length && <>
                <p className="font-bold text-slate-700">📦 Sản phẩm thường đặt kèm (Market Basket)</p>
                <div className="grid grid-cols-1 gap-2">
                  {crossSell.items.map((item) => (
                    <div key={item.product_id} className="flex items-center gap-2.5 rounded-xl border border-sky-200 bg-sky-50/60 p-2">
                      <img
                        src={window.resolveProductImg ? window.resolveProductImg(item.image_url, item.name, item.category, item.sku) : item.image_url}
                        onError={(e) => { if (window.buildFallbackProductSvg) { e.currentTarget.onerror = null; e.currentTarget.src = window.buildFallbackProductSvg(item.name, item.category, item.sku); } }}
                        alt={item.name}
                        className="w-12 h-10 rounded-lg object-cover border border-sky-100 shrink-0"
                      />
                      <div className="flex-1 min-w-0">
                        <div className="font-bold text-sky-950 truncate">{item.sku} · {item.name}</div>
                        <div className="text-[11px] text-sky-800">{item.confidence_pct}% đặt kèm · Gợi ý {item.suggested_quantity} {item.unit}</div>
                      </div>
                      {canApply && item.recommended_warehouse_id && (
                        <button
                          type="button"
                          onClick={() => handleApplyRecommendation(item)}
                          className="px-2.5 py-1 rounded-lg bg-sky-600 text-white font-bold text-[11px] hover:bg-sky-700 shrink-0"
                        >
                          Chọn
                        </button>
                      )}
                    </div>
                  ))}
                </div>
              </>}
            </div>
          )}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
            <div>
              <label className="text-[10px] font-bold text-slate-500 block mb-1">Nhận từ</label>
              <input value={newOrder.time_window_start} onChange={(e) => setNewOrder({ ...newOrder, time_window_start: e.target.value })} placeholder="08:00" className="w-full px-3 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
            </div>
            <div>
              <label className="text-[10px] font-bold text-slate-500 block mb-1">Đến</label>
              <input value={newOrder.time_window_end} onChange={(e) => setNewOrder({ ...newOrder, time_window_end: e.target.value })} placeholder="11:30" className="w-full px-3 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
            </div>
            <div>
              <label className="text-[10px] font-bold text-slate-500 block mb-1">Phí ship</label>
              <input type="number" step="10000" value={newOrder.shipping_fee} onChange={(e) => setNewOrder({ ...newOrder, shipping_fee: Number(e.target.value) })} placeholder="180000" className="w-full px-3 py-2 rounded-xl border border-sky-200 bg-slate-50/70" />
            </div>
          </div>
          <button type="submit" className="w-full py-2.5 rounded-full bg-gradient-to-r from-brand-600 to-emerald-500 text-white font-bold shadow-md shadow-brand-500/20">Lưu Đơn Hàng</button>
        </form>
      </div>

      {/* PHẦN AI ĐỀ XUẤT MUA NHẬP LOẠI HÀNG HÓA MỚI DỰA TRÊN DỮ LIỆU CŨ (CÓ ẢNH TỔNG QUÁT SẢN PHẨM) */}
      <div className="eco-card-glow bg-white p-6 rounded-3xl border border-emerald-200 shadow-sm space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-sky-100 pb-3">
          <div>
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-1 rounded-full bg-emerald-100 text-brand-700 font-extrabold text-[11px]">AI ASSORTMENT EXPANSION</span>
              <h4 className="font-extrabold text-sm sm:text-base text-slate-800 m-0">
                🚀 AI Đề xuất Mua Nhập Loại Hàng Hóa Mới (Phân tích từ Dữ liệu Lịch sử)
              </h4>
            </div>
            <p className="text-xs text-text-sub mt-1">
              Hệ thống tự động đối chiếu lịch sử đơn hàng cũ, nhóm SKU bán chạy và tệp khách hàng hiện hữu để gợi ý nhập các mặt hàng mới có tỷ lệ mua kèm cao nhất.
            </p>
          </div>
          {newImportsData?.summary && (
            <div className="flex flex-wrap gap-2 text-[11px]">
              <span className="px-3 py-1.5 rounded-xl bg-sky-50 border border-sky-100 font-bold text-slate-700">
                📊 Đã phân tích: <strong className="text-brand-700">{newImportsData.summary.historical_order_touches || 0}</strong> lượt đơn cũ ({newImportsData.summary.historical_units_sold || 0} đv)
              </span>
              <span className="px-3 py-1.5 rounded-xl bg-emerald-50 border border-emerald-200 font-bold text-brand-700">
                ✨ {newImportsData.recommendations?.length || 0} mặt hàng mới tiềm năng
              </span>
            </div>
          )}
        </div>

        {!newImportsData ? (
          <div className="p-4 text-xs text-text-sub">⏳ Đang phân tích dữ liệu lịch sử để đề xuất mặt hàng mới...</div>
        ) : (newImportsData.recommendations || []).length === 0 ? (
          <div className="p-4 text-xs text-emerald-700 bg-emerald-50 rounded-2xl">
            ✅ Kho của bạn đã nhập đầy đủ tất cả các nhóm mặt hàng đề xuất tiềm năng trong kỳ này!
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {newImportsData.recommendations.slice(0, 6).map((cand) => (
              <div key={cand.candidate_sku} className="rounded-2xl border border-sky-100 hover:border-emerald-300 bg-gradient-to-b from-white to-sky-50/30 p-4 flex flex-col justify-between gap-3 shadow-sm hover:shadow-md transition">
                <div className="space-y-3">
                  <div className="relative rounded-xl overflow-hidden border border-sky-100 bg-slate-100 h-36">
                    <img
                      src={window.resolveProductImg ? window.resolveProductImg(cand.image_url, cand.name, cand.category, cand.candidate_sku) : cand.image_url}
                      onError={(e) => { if (window.buildFallbackProductSvg) { e.currentTarget.onerror = null; e.currentTarget.src = window.buildFallbackProductSvg(cand.name, cand.category, cand.candidate_sku); } }}
                      alt={cand.name}
                      className="w-full h-full object-cover"
                    />
                    <span className="absolute top-2 left-2 px-2.5 py-1 rounded-full bg-slate-900/80 text-white font-mono font-bold text-[10px]">
                      {cand.candidate_sku} · {cand.category}
                    </span>
                    <span className="absolute top-2 right-2 px-2.5 py-1 rounded-full bg-emerald-600 text-white font-extrabold text-[10px] shadow">
                      🎯 {cand.confidence_score}% AI Match
                    </span>
                  </div>

                  <div>
                    <h5 className="font-extrabold text-xs sm:text-sm text-slate-800 leading-snug">{cand.name}</h5>
                    <div className="flex flex-wrap gap-1.5 mt-1.5">
                      {(cand.highlight_tags || []).map((tg, i) => (
                        <span key={i} className="px-2 py-0.5 rounded-full bg-amber-50 border border-amber-200 text-amber-800 font-semibold text-[10px]">
                          ★ {tg}
                        </span>
                      ))}
                    </div>
                  </div>

                  <div className="rounded-xl bg-emerald-50/70 border border-emerald-100 p-2.5 text-[11px] text-slate-700 space-y-1">
                    <div className="font-bold text-brand-700">📌 Căn cứ dữ liệu lịch sử:</div>
                    <p className="leading-relaxed">{cand.reason_vi}</p>
                  </div>

                  <div className="grid grid-cols-2 gap-2 text-[11px] bg-white p-2.5 rounded-xl border border-sky-100">
                    <div>
                      <span className="text-slate-400 block text-[10px]">SL đề xuất nhập</span>
                      <strong className="font-mono text-brand-700 text-xs">{cand.suggested_import_qty} {cand.unit}</strong>
                    </div>
                    <div>
                      <span className="text-slate-400 block text-[10px]">Đơn giá / Biên lãi</span>
                      <strong className="font-mono text-slate-800 text-xs">{fmtVnd(cand.unit_price)} (+{cand.expected_margin_pct}%)</strong>
                    </div>
                    <div>
                      <span className="text-slate-400 block text-[10px]">Vốn nhập dự kiến</span>
                      <strong className="font-mono text-slate-700">{fmtVnd(cand.estimated_capital_vnd)}</strong>
                    </div>
                    <div>
                      <span className="text-slate-400 block text-[10px]">Lợi nhuận kỳ vọng</span>
                      <strong className="font-mono text-emerald-600">+{fmtVnd(cand.estimated_profit_vnd)}</strong>
                    </div>
                  </div>
                </div>

                {canApply && (
                  <button
                    type="button"
                    disabled={importingSku === cand.candidate_sku}
                    onClick={() => handleImportNewProduct(cand)}
                    className="w-full py-2.5 rounded-xl bg-gradient-to-r from-brand-600 to-emerald-500 hover:from-brand-700 hover:to-emerald-600 text-white font-bold text-xs shadow-sm disabled:opacity-50 transition"
                  >
                    {importingSku === cand.candidate_sku
                      ? '⏳ Đang nhập vào Kho TiDB...'
                      : `📥 Nhập Mặt Hàng Mới (${cand.suggested_import_qty} ${cand.unit})`}
                  </button>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

function OrdersTableCard({ search, setSearch, statusFilter, setStatusFilter, provFilter, setProvFilter, setPage, page, paged, totalOrders, openDetail, changeStatus, removeOrder }) {
  const [confirmDel, setConfirmDel] = useState(null);
  return (
    <>
      <div className="lg:col-span-8 eco-card-glow bg-white p-6 rounded-3xl border border-sky-100 shadow-sm space-y-4">
        <div className="flex flex-wrap gap-2">
          <input value={search} onChange={(e) => { setSearch(e.target.value); setPage(1); }} placeholder="Tìm mã đơn / khách..." className="flex-1 min-w-[160px] text-xs px-3.5 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500" />
          <select value={statusFilter} onChange={(e) => { setStatusFilter(e.target.value); setPage(1); }} className="text-xs px-3 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
            <option value="ALL">Tất cả trạng thái</option><option value="PENDING">PENDING</option><option value="PROCESSING">PROCESSING</option><option value="SHIPPING">SHIPPING</option><option value="COMPLETED">COMPLETED</option><option value="CANCELLED">CANCELLED</option>
          </select>
          <select value={provFilter} onChange={(e) => { setProvFilter(e.target.value); setPage(1); }} className="text-xs px-3 py-2.5 rounded-xl border border-sky-200 bg-slate-50/70">
            <option value="ALL">Tất cả Tỉnh/TP</option><option value="TP.HCM">TP.HCM</option><option value="Bình Dương">Bình Dương</option><option value="Đồng Nai">Đồng Nai</option>
          </select>
        </div>
        {paged.length === 0 ? <EmptyState /> : (
          <div className="overflow-x-auto">
            <table className="w-full text-xs text-left">
              <thead className="bg-sky-50/70 text-text-sub"><tr><th className="p-2.5">Mã đơn</th><th className="p-2.5">Khách hàng</th><th className="p-2.5">KL</th><th className="p-2.5">Giá trị</th><th className="p-2.5">Trạng thái</th><th className="p-2.5">Tác vụ</th></tr></thead>
              <tbody>
                {paged.map((o) => (
                  <tr key={o.id} className="border-t border-sky-100/80 hover:bg-emerald-50/30 transition">
                    <td className="p-2.5 font-mono font-bold text-brand-700 cursor-pointer hover:underline" onClick={() => openDetail(o.id)}>{o.order_code}</td>
                    <td className="p-2.5"><div>{o.customer_name}</div><div className="text-[10px] text-text-sub">{o.district}, {o.province}</div></td>
                    <td className="p-2.5 font-mono">{o.total_weight_kg}kg</td>
                    <td className="p-2.5 font-mono">{fmtVnd(o.total_amount)}</td>
                    <td className="p-2.5">
                      <select value={o.status} onChange={(e) => changeStatus(o.id, e.target.value)} className="text-[11px] px-2 py-1 rounded-lg border border-sky-200 bg-slate-50 font-bold">
                        <option>PENDING</option><option>PROCESSING</option><option>SHIPPING</option><option>COMPLETED</option><option>CANCELLED</option>
                      </select>
                    </td>
                    <td className="p-2.5 flex gap-2 whitespace-nowrap"><button onClick={() => openDetail(o.id)} className="text-blue-600 font-bold hover:underline">Xem</button><button onClick={() => setConfirmDel(o)} className="text-red-500 font-bold hover:underline">Xóa</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        <PaginationBar total={totalOrders} page={page} pageSize={8} onPage={setPage} />
      </div>
      <ConfirmModal
        open={!!confirmDel}
        title="Xác nhận xóa đơn hàng"
        message={`Bạn có chắc muốn xóa đơn hàng "${confirmDel?.order_code}"?`}
        confirmText="Xóa đơn"
        onCancel={() => setConfirmDel(null)}
        onConfirm={async () => {
          const id = confirmDel.id;
          setConfirmDel(null);
          await removeOrder(id);
        }}
      />
    </>
  );
}

Object.assign(window, { OrdersView });
