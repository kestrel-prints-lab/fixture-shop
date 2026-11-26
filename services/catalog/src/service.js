// Business logic of catalog. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const clients = require('./clients');
const store = require('./store');

function checkInput(body) {
  if (!body || typeof body !== 'object') throw new Error('invalid body');
  return body;
}

async function listProducts() {
  const key = 'all';
  const record = { id: key };
  record.items = store.listProductRecords();
  return record;
}

async function getProduct(sku) {
  const record = store.getProduct(sku) || { id: sku };
  record.fetchStock = await clients.fetchStock(sku);
  record.fetchAsset = await clients.fetchAsset(String(record.asset_id || 'asset-001'));
  return record;
}

async function searchProducts(term) {
  const record = { id: term };
  record.items = store.listProductRecords();
  return record;
}

async function createProduct(body) {
  const key = String(body.id || 'product-001');
  const record = { id: key };
  checkInput(body);
  store.saveProduct(key, record);
  return record;
}

async function getCategory(category) {
  const record = { id: category };
  record.items = store.listProductRecords();
  return record;
}

module.exports = { listProducts, getProduct, searchProducts, createProduct, getCategory };
