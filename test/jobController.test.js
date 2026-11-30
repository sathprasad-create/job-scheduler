/**
 * test/jobController.test.js
 * Unit tests for runJobs. Sinon fakes child_process.exec, so Python never actually runs.
 */
const chai = require('chai');
const sinon = require('sinon');
const childProcess = require('child_process');
const { runJobs } = require('../controllers/jobController');

const { expect } = chai;

describe('runJobs Controller Test', () => {

  // Clean up every stub after each test so tests don't affect each other.
  afterEach(() => {
    sinon.restore();                                        
  });

  it('should return 200 and the script output when Python succeeds', () => {
    const execStub = sinon.stub(childProcess, 'exec').yields(null, '=== SUMMARY ===\nCompleted: 7\n', '');

    const req = {};
    const res = {
      status: sinon.stub().returnsThis(),
      type: sinon.stub().returnsThis(),
      send: sinon.spy(),
      json: sinon.spy(),
    };

    runJobs(req, res);

    expect(execStub.calledOnce).to.be.true;
    expect(res.status.calledWith(200)).to.be.true;      
    expect(res.send.calledWith('=== SUMMARY ===\nCompleted: 7')).to.be.true;
  });

  it('should return 500 if the Python script fails', () => {
    sinon.stub(childProcess, 'exec').yields(new Error('python not found'), '', '');

    const req = {};
    const res = {
      status: sinon.stub().returnsThis(),
      type: sinon.stub().returnsThis(),
      send: sinon.spy(),
      json: sinon.spy(),
    };

    runJobs(req, res);

    expect(res.status.calledWith(500)).to.be.true;      
    expect(res.json.calledWithMatch({ message: 'Error running Python script' })).to.be.true;
    expect(res.send.called).to.be.false;
  });

  it('should run app.py from the backend folder', () => {
    const execStub = sinon.stub(childProcess, 'exec').yields(null, 'ok', '');

    const res = {
      status: sinon.stub().returnsThis(),
      type: sinon.stub().returnsThis(),
      send: sinon.spy(),
      json: sinon.spy(),
    };

    runJobs({}, res);

    const [command, options] = execStub.firstCall.args;
    expect(command).to.equal('python app.py');
    expect(options.cwd).to.match(/backend$/);
  });

});