// Outbound HTTP calls made by promotions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const axios = require('axios');

const CATALOG_URL = process.env.CATALOG_URL;

async function fetchProduct(sku) {
  const resp = await axios.get(`${CATALOG_URL}/catalog/products/${sku}`);
  return resp.data;
}

module.exports = { fetchProduct };
