const express = require('express');
const axios = require('axios');

const CATALOGUE = [
  { sku: 'mug-001', name: 'Mug' },
  { sku: 'tee-002', name: 'T-shirt' },
  { sku: 'bag-003', name: 'Tote bag' },
];

// Downstream enrichment pipeline (pipeline/stage1 in the test environment).
const ENRICH_URL = process.env.ENRICH_URL;

const router = express.Router();

async function searchProducts(req, res) {
  const q = String(req.query.q || '').toLowerCase();
  const hits = CATALOGUE.filter((p) => p.name.toLowerCase().includes(q));
  const resp = await axios.post(`${ENRICH_URL}/v1/enrich`, { records: hits });
  res.json(resp.data);
}

function suggest(req, res) {
  const q = String(req.query.q || '').toLowerCase();
  res.json(CATALOGUE.map((p) => p.name).filter((n) => n.toLowerCase().startsWith(q)));
}

router.get('/products', searchProducts);
router.get('/suggest', suggest);

const app = express();
app.use('/search', router);
app.get('/healthz', (req, res) => res.json({ status: 'ok' }));

const port = Number(process.env.PORT || 8080);
app.listen(port, () => console.log(`search listening on ${port}`));
