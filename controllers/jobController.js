/**
 * controllers/jobController.js
 * Runs the Python job scheduler and returns its output.
 */
const childProcess = require('child_process');
const path = require('path');

const runJobs = (req, res) => {
  const cwd = path.join(__dirname, '..', 'backend');
  childProcess.exec('python app.py', { cwd }, (error, stdout) => {
    if (error) {
      return res.status(500).json({ message: 'Error running Python script' });
    }
    res.status(200).type('text/plain').send(stdout.trim());
  });
};

module.exports = { runJobs };