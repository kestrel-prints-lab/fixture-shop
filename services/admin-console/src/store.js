// In-memory storage for user records. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const records = new Map();

function getUser(key) {
  return records.get(key) || null;
}

function saveUser(key, record) {
  records.set(key, record);
  return record;
}

function listUserRecords() {
  return [...records.values()];
}

function deleteUser(key) {
  records.delete(key);
}

module.exports = { getUser, saveUser, listUserRecords, deleteUser };
