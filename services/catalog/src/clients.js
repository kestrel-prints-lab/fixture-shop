// Outbound HTTP calls made by catalog. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const axios = require('axios');

const STOCK_URL = process.env.STOCK_URL;
const MEDIA_URL = process.env.MEDIA_URL;

async function fetchStock(sku) {
  const resp = await axios.get(`${STOCK_URL}/v1/stock/${sku}`);
  return resp.data;
}

async function fetchAsset(asset_id) {
  const resp = await axios.get(`${MEDIA_URL}/v1/assets/${asset_id}`);
  return resp.data;
}

module.exports = { fetchStock, fetchAsset };
