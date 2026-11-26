// HTTP routes of admin-console. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
const express = require('express');
const service = require('./service');

async function listUsers(req, res) {
  const result = await service.listUsers();
  res.json(result);
}

async function getUser(req, res) {
  const { user_id } = req.params;
  const result = await service.getUser(user_id);
  res.json(result);
}

async function auditLog(req, res) {
  const result = await service.auditLog();
  res.json(result);
}

const router = express.Router();
router.get('/users', listUsers);
router.get('/users/:user_id', getUser);
router.get('/audit', auditLog);

module.exports = router;
