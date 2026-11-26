const express = require('express');

const stock = new Map([
  ['mug-001', 12],
  ['tee-002', 40],
  ['bag-003', 0],
]);

function listItems(req, res) {
  res.json([...stock.entries()].map(([sku, qty]) => ({ sku, qty })));
}

function getItem(req, res) {
  if (!stock.has(req.params.sku)) return res.status(404).json({ error: 'not found' });
  return res.json({ sku: req.params.sku, qty: stock.get(req.params.sku) });
}

const router = express.Router();
router.get('/items', listItems);
router.get('/items/:sku', getItem);

const app = express();
app.use('/inventory', router);
app.get('/healthz', (req, res) => res.json({ status: 'ok' }));

const port = Number(process.env.PORT || 8080);
app.listen(port, () => console.log(`inventory listening on ${port}`));
