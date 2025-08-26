document.getElementById('edgeForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const from = document.getElementById('from').value;
    const to = document.getElementById('to').value;
    const weight = parseInt(document.getElementById('weight').value);
  
    await fetch('/add-edge', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ from, to, weight })
    });
  
    document.getElementById('edgeForm').reset();
    showOutput("Edge added.");
  });
  
  async function getMST() {
    const res = await fetch('/get-mst');
    const data = await res.json();
    const lines = data.mst.map(edge => `${edge.from} - ${edge.to} (${edge.weight})`);
    lines.push(`\nTotal Cost: ${data.cost}`);
    showOutput(lines.join('\n'));
  }
  
  async function checkConnectivity() {
    const res = await fetch('/check-connected');
    const data = await res.json();
    showOutput(`Graph is ${data.connected ? "connected ✅" : "not connected ❌"}`);
  }
  
  async function clearGraph() {
    await fetch('/clear-graph', { method: 'POST' });
    showOutput("Graph cleared.");
  }
  
  function showOutput(text) {
    document.getElementById('output').innerText = text;
  }
  