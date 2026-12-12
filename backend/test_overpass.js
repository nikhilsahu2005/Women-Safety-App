const latitude = 28.6139, longitude = 77.2090;
const query = '[out:json][timeout:15];node["amenity"="police"](around:5000,' + latitude + ',' + longitude + ');out;';
const url = 'https://overpass-api.de/api/interpreter?data=' + encodeURIComponent(query);
(async () => {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 15000);
  try {
    const res = await fetch(url, {
      signal: controller.signal,
      headers: { 'Accept': 'application/json', 'User-Agent': 'WomenSafetySOS/1.0' },
    });
    console.log('status', res.status);
    const json = await res.json();
    console.log('elements', json.elements.length);
    const candidates = json.elements.map((el) => {
      const lat = el.lat;
      const lon = el.lon;
      if (lat == null || lon == null) return null;
      const tags = el.tags || {};
      return { name: tags.name || 'Police Station', lat, lon };
    }).filter(Boolean);
    console.log('candidates', candidates.length);
    console.log(JSON.stringify(candidates[0]));
  } catch (e) {
    console.error('ERR', e.message);
  } finally {
    clearTimeout(timer);
  }
  process.exit(0);
})();