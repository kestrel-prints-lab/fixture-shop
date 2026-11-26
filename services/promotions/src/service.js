// Business logic of promotions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const clients = require('./clients');
const store = require('./store');

function checkInput(body) {
  if (!body || typeof body !== 'object') throw new Error('invalid body');
  return body;
}

async function evaluate(body) {
  const key = String(body.id || 'promotion-001');
  const record = { id: key };
  record.fetchProduct = await clients.fetchProduct(String(body.sku || 'sku-001'));
  record.items = store.listPromotionRecords();
  return record;
}

async function listActive() {
  const key = 'all';
  const record = { id: key };
  record.items = store.listPromotionRecords();
  return record;
}

async function getPromotion(code) {
  const record = store.getPromotion(code) || { id: code };
  return record;
}

async function createPromotion(body) {
  const key = String(body.id || 'promotion-001');
  const record = { id: key };
  checkInput(body);
  store.savePromotion(key, record);
  return record;
}

module.exports = { evaluate, listActive, getPromotion, createPromotion };
