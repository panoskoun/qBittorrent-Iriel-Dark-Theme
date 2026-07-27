// Tool: Fetch SVG icons from Supericons MCP
// Usage: node get-icon.js search <query> [library] [style]
//        node get-icon.js get <icon-ref> [library]
//        node get-icon.js list-libraries

const { spawn } = require('child_process');
const readline = require('readline');

const proc = spawn('cmd.exe', ['/c', 'npx', '-y', '@supericons/mcp@latest'], {
  stdio: ['pipe', 'pipe', 'pipe']
});

let rl = readline.createInterface({ input: proc.stdout, terminal: false });
let messageId = 0;
let pending = {};

function sendRequest(method, params = {}) {
  messageId++;
  const req = JSON.stringify({ jsonrpc: '2.0', id: messageId, method, params }) + '\n';
  proc.stdin.write(req);
  return new Promise((resolve) => { pending[messageId] = resolve; });
}

rl.on('line', (line) => {
  try {
    const msg = JSON.parse(line);
    if (msg.id && pending[msg.id]) {
      pending[msg.id](msg);
      delete pending[msg.id];
    }
  } catch (e) { /* ignore */ }
});

proc.stderr.on('data', () => {});

async function main() {
  const [cmd, ...args] = process.argv.slice(2);

  await sendRequest('initialize', {
    protocolVersion: '2024-11-05', capabilities: {},
    clientInfo: { name: 'opencode-script', version: '1.0.0' }
  });
  proc.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
  await new Promise(r => setTimeout(r, 1000));

  let result;
  if (cmd === 'search') {
    const [query, library, style] = args;
    result = await sendRequest('tools/call', {
      name: 'search_icons',
      arguments: { query: query || 'stop', library: library || 'lucide', style: style || 'outline' }
    });
  } else if (cmd === 'get') {
    const [iconId, library] = args;
    result = await sendRequest('tools/call', {
      name: 'get_icon',
      arguments: { id: iconId, library: library || 'lucide' }
    });
  } else if (cmd === 'list-libraries') {
    result = await sendRequest('tools/call', { name: 'list_libraries', arguments: {} });
  } else {
    console.error('Usage: node get-icon.js search|get|list-libraries [args...]');
    proc.kill();
    process.exit(1);
  }

  const content = result?.result?.content?.[0]?.text;
  if (content) {
    try {
      const parsed = JSON.parse(content);
      console.log(JSON.stringify(parsed, null, 2));
    } catch {
      console.log(content);
    }
  } else {
    console.log(JSON.stringify(result, null, 2));
  }

  proc.kill();
}

main();
