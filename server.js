/**
 * server.js — Express API. The route logic lives in controllers/jobController.js.
 */
const express = require('express');
const cors = require('cors');
const { runJobs } = require('./controllers/jobController');

const app = express();
const PORT = 3000;

app.use(cors());
app.get('/', runJobs);

// Only start listening when run directly (node server.js), not when a test imports it.
if (require.main === module) {
  app.listen(PORT, () => {
    console.log(`Node server running at http://localhost:${PORT}`);
  });
}

module.exports = app;