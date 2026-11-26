// HTTP routes of promotions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const express = require('express');
const service = require('./service');

async function evaluate(req, res) {
  const body = req.body || {};
  const result = await service.evaluate(body);
  res.json(result);
}

async function listActive(req, res) {
  const result = await service.listActive();
  res.json(result);
}

async function getPromotion(req, res) {
  const { code } = req.params;
  const result = await service.getPromotion(code);
  res.json(result);
}

async function createPromotion(req, res) {
  const body = req.body || {};
  const result = await service.createPromotion(body);
  res.json(result);
}

const router = express.Router();
router.post('/evaluate', evaluate);
router.get('/active', listActive);
router.get('/codes/:code', getPromotion);
router.post('/codes', createPromotion);

module.exports = router;
