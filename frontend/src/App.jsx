import { useState } from 'react';
import './App.css';

function App() {
  const [message, setMessage] = useState('');
  const [code, setCode] = useState('');
  const [chat, setChat] = useState([]);

  const sendChat = async () => {
    const res = await fetch('https://orange-journey-97x64rj44jf7gv.github.dev/t', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, code })
    });
    const data = await res.json();
    const reply = data.reply || data.error;
    setChat([...chat, { message, code, reply }]);
    setMessage('');
  };

  return (
    <div className="bg-gray-900 min-h-screen text-white p-6 font-mono">
      <h1 className="text-3xl font-bold text-green-400 mb-4">AI Coding Copilot 🚀</h1>
      <textarea
        className="w-full p-2 bg-gray-800 text-white mb-2"
        rows="6"
        placeholder="Paste your code here..."
        value={code}
        onChange={e => setCode(e.target.value)}
      />
      <input
        type="text"
        placeholder="Ask something about the code..."
        value={message}
        onChange={e => setMessage(e.target.value)}
        className="w-full p-2 bg-gray-800 mb-4"
      />
      <button
        onClick={sendChat}
        className="bg-green-500 hover:bg-green-400 text-black px-4 py-2 rounded">
        Send
      </button>
      <div className="mt-6 space-y-4">
        {chat.map((c, i) => (
          <div key={i} className="bg-gray-800 p-4 rounded">
            <p className="text-green-300">Q: {c.message}</p>
            <pre className="whitespace-pre-wrap text-sm text-white">{c.code}</pre>
            <p className="text-blue-300">💡 {c.reply}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;