const haversineKm = (lat1, lon1, lat2, lon2) => {
  const R = 6371;
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat / 2) ** 2 +
    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * Math.sin(dLon / 2) ** 2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
};

const buildAddress = (tags) => {
  if (!tags) return null;
  if (tags['addr:full']) return tags['addr:full'];
  const parts = [tags['addr:housenumber'], tags['addr:street'], tags['addr:suburb'], tags['addr:city'], tags['addr:postcode']].filter(Boolean);
  return parts.length ? parts.join(', ') : null;
};

const findNearestPoliceStation = async (latitude, longitude) => {
  if (latitude == null || longitude == null) return null;
  const query = '[out:json][timeout:15];node["amenity"="police"](around:5000,' + latitude + ',' + longitude + ');out;';
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 15000);
  try {
    const url = 'https://overpass-api.de/api/interpreter?data=' + encodeURIComponent(query);
    const res = await fetch(url, {
      signal: controller.signal,
      headers: { 'Accept': 'application/json', 'User-Agent': 'WomenSafetySOS/1.0' },
    });
    if (!res.ok) return null;
    const json = await res.json();
    const elements = Array.isArray(json.elements) ? json.elements : [];
    const candidates = elements.map((el) => {
      const lat = el.lat;
      const lon = el.lon;
      if (lat == null || lon == null) return null;
      const tags = el.tags || {};
      return {
        name: tags.name || tags['name:en'] || 'Police Station',
        phone: tags.phone || tags['contact:phone'] || tags['contact:mobile'] || null,
        address: buildAddress(tags),
        latitude: lat,
        longitude: lon,
        distanceKm: haversineKm(latitude, longitude, lat, lon),
        mapLink: 'https://www.google.com/maps?q=' + lat + ',' + lon,
      };
    }).filter(Boolean);
    if (candidates.length === 0) return null;
    candidates.sort((a, b) => a.distanceKm - b.distanceKm);
    return candidates[0];
  } catch (err) {
    return null;
  } finally {
    clearTimeout(timer);
  }
};

module.exports = { findNearestPoliceStation };