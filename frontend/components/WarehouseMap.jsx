import React, { useState, useEffect } from 'react';
import EcoLeafletMap from './EcoLeafletMap';

/**
 * WarehouseMap – shows a Leaflet map that updates based on the provided address.
 * It uses OpenStreetMap Nominatim geocoding (public API) to resolve the address to
 * latitude/longitude. The lookup is debounced to avoid spamming the service while the
 * user types.
 *
 * Props:
 *   address: string – the current address input value.
 *   onLocationChange: (lat: number, lng: number) => void – callback invoked when a
 *                     location is successfully geocoded.
 */
function WarehouseMap({ address, onLocationChange }) {
  const [position, setPosition] = useState(null); // { lat, lng }
  const [error, setError] = useState(null);

  // Debounce address changes (500 ms)
  useEffect(() => {
    if (!address) {
      setPosition(null);
      setError(null);
      return;
    }
    const handler = setTimeout(() => {
      // Nominatim public endpoint (CORS enabled)
      const url = `https://nominatim.openstreetmap.org/search?format=json&q=${encodeURIComponent(
        address
      )}`;
      fetch(url, { headers: { 'User-Agent': 'AIinEcoApp/1.0' } })
        .then((res) => res.json())
        .then((data) => {
          if (data && data.length > 0) {
            const { lat, lon } = data[0];
            const latNum = Number(lat);
            const lngNum = Number(lon);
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
    <div className="mt-4">
      {error && <div className="text-red-600 text-sm mb-2">{error}</div>}
      <div className="h-[320px] w-full">
        {position ? (
          <EcoLeafletMap
            depot={position}
            routes={[]}
            heightClass="h-[320px]"
            defaultTheme="osm"
            zoom={15}
            openDepotPopup={false}
          />
        ) : (
          <div className="flex items-center justify-center h-full text-gray-500">
            Nhập địa chỉ để xem bản đồ
          </div>
        )}
      </div>
    </div>
  );
}

export default WarehouseMap;
