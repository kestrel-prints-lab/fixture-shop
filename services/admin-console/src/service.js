// Business logic of admin-console. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const clients = require('./clients');
const store = require('./store');

async function listUsers() {
  const key = 'all';
  const record = { id: key };
  record.items = store.listUserRecords();
  return record;
}

async function getUser(user_id) {
  const record = store.getUser(user_id) || { id: user_id };
  record.lookupAccount = await clients.lookupAccount(user_id);
  return record;
}

async function auditLog() {
  const key = 'all';
  const record = { id: key };
  record.items = store.listUserRecords();
  return record;
}

module.exports = { listUsers, getUser, auditLog };
