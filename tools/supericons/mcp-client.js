const { spawn } = require('child_process');
const readline = require('readline');

const proc = spawn('cmd.exe', ['/c', 'npx', '-y', '@supericons/mcp@latest'], {
  stdio: ['pipe', 'pipe', 'pipe']
});

let rl = readline.createInterface({
  input: proc.stdout,
  terminal: false
});

let messageId = 0;
let pending = {};

function sendRequest(method, params = {}) {
  messageId++;
  const req = JSON.stringify({
    jsonrpc: '2.0',
    id: messageId,
    method,
    params
  }) + '\n';
  proc.stdin.write(req);
  return new Promise((resolve) => {
    pending[messageId] = resolve;
  });
}

rl.on('line', (line) => {
  try {
    const msg = JSON.parse(line);
    if (msg.id && pending[msg.id]) {
      pending[msg.id](msg);
      delete pending[msg.id];
    } else if (msg.method === 'log.message' || msg.method?.startsWith('notifications/')) {
      // ignore notifications
    } else {
      console.error('UNHANDLED:', JSON.stringify(msg));
    }
  } catch (e) {
    console.error('PARSE ERROR:', e.message, line);
  }
});

proc.stderr.on('data', (d) => {
  console.error('STDERR:', d.toString());
});

async function main() {
  try {
    // Initialize
    const init = await sendRequest('initialize', {
      protocolVersion: '2024-11-05',
      capabilities: {},
      clientInfo: { name: 'opencode-script', version: '1.0.0' }
    });
    console.error('Initialize OK');
    
    // Send initialized notification
    proc.stdin.write(JSON.stringify({
      jsonrpc: '2.0',
      method: 'notifications/initialized'
    }) + '\n');
    
    await new Promise(r => setTimeout(r, 1000));

    // Search for stop icon
    console.error('Searching for stop icons...');
    const search = await sendRequest('tools/call', {
      name: 'search_icons',
      arguments: {
        query: 'stop square media-stop halt',
        library: 'lucide',
        style: 'outline'
      }
    });
    console.log(JSON.stringify(search, null, 2));
    
    proc.kill();
  } catch (err) {
    console.error('Error:', JSON.stringify(err));
    proc.kill();
  }
}

main();
