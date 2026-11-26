// In-memory storage for product records. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const records = new Map();

function getProduct(key) {
  return records.get(key) || null;
}

function saveProduct(key, record) {
  records.set(key, record);
  return record;
}

function listProductRecords() {
  return [...records.values()];
}

function deleteProduct(key) {
  records.delete(key);
}

module.exports = { getProduct, saveProduct, listProductRecords, deleteProduct };
