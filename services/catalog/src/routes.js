// HTTP routes of catalog. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const express = require('express');
const service = require('./service');

async function listProducts(req, res) {
  const result = await service.listProducts();
  res.json(result);
}

async function getProduct(req, res) {
  const { sku } = req.params;
  const result = await service.getProduct(sku);
  res.json(result);
}

async function searchProducts(req, res) {
  const { term } = req.params;
  const result = await service.searchProducts(term);
  res.json(result);
}

async function createProduct(req, res) {
  const body = req.body || {};
  const result = await service.createProduct(body);
  res.json(result);
}

async function getCategory(req, res) {
  const { category } = req.params;
  const result = await service.getCategory(category);
  res.json(result);
}

const router = express.Router();
router.get('/products', listProducts);
router.get('/products/:sku', getProduct);
router.get('/products/search/:term', searchProducts);
router.post('/products', createProduct);
router.get('/categories/:category', getCategory);

module.exports = router;
