import { useEffect, useRef, useState } from 'react'
import './App.css'

const API_URL = 'http://127.0.0.1:56878'

function App() {
  const [prompt, setPrompt] = useState('')
  const [status, setStatus] = useState('idle')
  const [messages, setMessages] = useState([])
  const [currentStep, setCurrentStep] = useState('Waiting for a command')
  const [result, setResult] = useState('')
  const [error, setError] = useState('')
  const chatRef = useRef(null)

  const pollStatus = async () => {
    try {
      const response = await fetch(`${API_URL}/api/status`)
      if (!response.ok) throw new Error('Backend is unavailable')
      const data = await response.json()
      setStatus(data.status)
      setMessages(data.messages)
      setCurrentStep(data.currentStep || 'Waiting for a command')
      setResult(data.result)
      setError('')
    } catch (requestError) {
      setError(requestError.message)
    }
  }

  useEffect(() => {
    pollStatus()
    const timer = window.setInterval(pollStatus, 700)
    return () => window.clearInterval(timer)
  }, [])

  useEffect(() => {
    if (chatRef.current) {
      chatRef.current.scrollTop = chatRef.current.scrollHeight
    }
  }, [messages])

  const submitTask = async (event) => {
    event.preventDefault()
    if (!prompt.trim() || status === 'running') return
    setError('')
    try {
      const response = await fetch(`${API_URL}/api/tasks`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: prompt.trim() }),
      })
      const data = await response.json()
      if (!response.ok || !data.accepted) throw new Error(data.reason || 'Task was rejected')
    } catch (requestError) {
      setError(requestError.message)
    }
  }

  const reset = async () => {
    await fetch(`${API_URL}/api/reset`, { method: 'POST' })
    setPrompt('')
    setResult('')
    pollStatus()
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <span className="brand-mark">AC</span>
          <span className="brand-name">Agent Command Center</span>
        </div>
        <div className="system-status">
          <span className={status === 'running' ? 'pulse-dot active' : 'pulse-dot'} />
          {status === 'running' ? 'Agents active' : 'System ready'}
        </div>
      </header>

      <section className="workspace">
        <aside className="agent-panel">
          <p className="eyebrow">Mission control</p>
          <h1>Orchestrate your AI agents</h1>
          <p className="intro">Issue one task and let the Controller coordinate two specialist agents.</p>

          <div className="agents">
            <AgentCard name="Controller" role="Commander" status={status === 'running' ? 'Directing' : 'Standby'} icon="C" />
            <AgentCard name="Agent Alpha" role="Analyst" status={status === 'running' ? 'Working' : 'Standby'} icon="A" />
            <AgentCard name="Agent Beta" role="Executor" status={status === 'running' ? 'Working' : 'Standby'} icon="B" />
          </div>

          <form className="command-box" onSubmit={submitTask}>
            <label htmlFor="task">Task command</label>
            <textarea
              id="task"
              value={prompt}
              onChange={(event) => setPrompt(event.target.value)}
              placeholder="Example: Create a launch plan for a mobile app..."
              rows="4"
            />
            {error && <p className="error">{error}</p>}
            <button type="submit" disabled={!prompt.trim() || status === 'running'}>
              {status === 'running' ? 'Task in progress' : 'Send to agents'}
            </button>
          </form>
        </aside>

        <section className="activity-panel">
          <div className="activity-header">
            <div>
              <p className="eyebrow">Live activity</p>
              <h2>Agent conversation</h2>
            </div>
            <button className="reset-button" type="button" onClick={reset}>Reset</button>
          </div>

          <div className="current-step">
            <span className={status === 'running' ? 'spinner' : 'step-check'} />
            <div>
              <small>Current operation</small>
              <strong>{currentStep}</strong>
            </div>
          </div>

          <div className="chat" ref={chatRef}>
            {messages.length === 0 ? (
              <div className="empty-state">
                <div className="empty-grid">C <span>→</span> A <span>•</span> B</div>
                <p>Send a command to begin agent communication.</p>
              </div>
            ) : (
              messages.map((message) => (
                <article className={`message ${message.agent === 'Controller' ? 'controller' : ''}`} key={message.id}>
                  <div className="avatar">{message.agent === 'Controller' ? 'C' : message.agent === 'Agent Alpha' ? 'A' : 'B'}</div>
                  <div className="message-body">
                    <div className="message-meta">
                      <strong>{message.agent}</strong>
                      <span>{message.role}</span>
                      <time>{message.time}</time>
                    </div>
                    <p>{message.content}</p>
                  </div>
                </article>
              ))
            )}
          </div>

          {result && (
            <section className="result-card">
              <div>
                <span className="result-icon">✓</span>
                <h3>Final result</h3>
              </div>
              <pre>{result}</pre>
            </section>
          )}
        </section>
      </section>
    </main>
  )
}

function AgentCard({ name, role, status, icon }) {
  return (
    <article className="agent-card">
      <div className="agent-avatar">{icon}</div>
      <div>
        <strong>{name}</strong>
        <span>{role}</span>
      </div>
      <div className="agent-status">
        <span className={status === 'Standby' ? 'status-dot' : 'status-dot live'} />
        {status}
      </div>
    </article>
  )
}

export default App
