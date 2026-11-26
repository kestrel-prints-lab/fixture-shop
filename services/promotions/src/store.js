// In-memory storage for promotion records. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const records = new Map();

function getPromotion(key) {
  return records.get(key) || null;
}

function savePromotion(key, record) {
  records.set(key, record);
  return record;
}

function listPromotionRecords() {
  return [...records.values()];
}

function deletePromotion(key) {
  records.delete(key);
}

module.exports = { getPromotion, savePromotion, listPromotionRecords, deletePromotion };
