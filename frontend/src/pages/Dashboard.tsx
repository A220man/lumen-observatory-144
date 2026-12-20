import { useState, useEffect } from 'react'
import './Dashboard.css'

interface Agent {
  id: string
  name: string
  description: string | null
  version: string | null
  config: Record<string, any> | null
  status: 'online' | 'offline' | 'pending'
  created_at: string
}

interface HealthResponse {
  status: string
  service: string
}

interface AgentsListResponse {
  items: Agent[]
  total: number
}

export default function Dashboard() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [agents, setAgents] = useState<Agent[]>([])
  const [agentsLoading, setAgentsLoading] = useState(true)
  const [agentsError, setAgentsError] = useState<string | null>(null)

  useEffect(() => {
    // Fetch health
    fetch('/api/v1/health')
      .then(res => res.json())
      .then(data => {
        setHealth(data)
      })
      .catch(() => {
        setHealth({ status: 'checking', service: 'lumen-observatory-api' })
      })

    // Fetch agents list
    fetch('/api/v1/agents/')
      .then(async res => {
        if (!res.ok) {
          const text = await res.text()
          setAgentsError(text || 'Failed to fetch agents')
          setAgentsLoading(false)
          return
        }
        const data: AgentsListResponse = await res.json
        setAgents(data.items)
        setAgentsLoading(false)
      })
      .catch(err => {
        setAgentsError(err.message || 'Failed to fetch agents')
        setAgentsLoading(false)
      })
  }, [])

  if (agentsLoading && agents.length === 0) {
    return (
      <div className="dashboard">
        <div className="dashboard-header">
          <h1>Dashboard</h1>
          <p>Welcome to Lumen Observatory - Agent Management Platform</p>
        </div>
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-icon">🤖</div>
            <div className="stat-content">
              <span className="stat-value">0</span>
              <span className="stat-label">Agents Registered</span>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">⚡</div>
            <div className="stat-content">
              <span className="stat-value">0</span>
              <span className="stat-label">Executions Today</span>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">📁</div>
            <div className="stat-content">
              <span className="stat-value">0</span>
              <span className="stat-label">Workspaces</span>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">{health ? '✅' : '⏳'}</div>
            <div className="stat-content">
              <span className="stat-value">{health?.status || 'Loading...'}</span>
              <span className="stat-label">API Status</span>
            </div>
          </div>
        </div>

        <section className="section">
          <h2>Agents</h2>
          <div className="empty-state">
            <p>Loading agents...</p>
          </div>
        </section>
      </div>
    )
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Dashboard</h1>
        <p>Welcome to Lumen Observatory - Agent Management Platform</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">🤖</div>
          <div className="stat-content">
            <span className="stat-value">{agents.length}</span>
            <span className="stat-label">Agents Registered</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">⚡</div>
          <div className="stat-content">
            <span className="stat-value">0</span>
            <span className="stat-label">Executions Today</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">📁</div>
          <div className="stat-content">
            <span className="stat-value">0</span>
            <span className="stat-label">Workspaces</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">{health ? '✅' : '⏳'}</div>
          <div className="stat-content">
            <span className="stat-value">{health?.status || 'Loading...'}</span>
            <span className="stat-label">API Status</span>
          </div>
        </div>
      </div>

      <section className="section">
        <h2>Agents</h2>
        {agents.length > 0 ? (
          <div className="agent-list">
            {agents.map((agent) => (
              <div
                key={agent.id}
                className="agent-card"
                style={{
                  borderLeft: '3px solid',
                  borderLeftColor: agent.status === 'online' ? '#10b981' : agent.status === 'offline' ? '#ef4444' : '#f59e0b',
                }}
              >
                <div className="agent-info">
                  <div className="agent-name">{agent.name}</div>
                  <div className="agent-desc">{agent.description || '-'}</div>
                  <div className="agent-meta">
                    <span>v{agent.version || '0.0.0'}</span>
                    <span>{agent.status}</span>
                  </div>
                </div>
                <div className="agent-actions">
                  <button>View</button>
                  <button>Edit</button>
                  <button>Delete</button>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="empty-state">
            <p>No agents registered. <button className="btn btn-primary" onClick={() => window.location.href='/api/v1/agents/'} style={{marginLeft: '8px' }}>Add Agent</button></p>
          </div>
        )}
      </section>

      <section className="section">
        <h2>Recent Activity</h2>
        <div className="empty-state">
          <p>No activity yet. Register your first agent to get started!</p>
        </div>
      </section>
    </div>
  )
}
