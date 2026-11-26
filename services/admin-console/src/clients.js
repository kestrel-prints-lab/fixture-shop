// Outbound HTTP calls made by admin-console. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const axios = require('axios');

const ACCOUNTS_URL = process.env.ACCOUNTS_URL;

async function lookupAccount(user_id) {
  const resp = await axios.get(`${ACCOUNTS_URL}/account/${user_id}`);
  return resp.data;
}

module.exports = { lookupAccount };
