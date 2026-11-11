import { useEffect, useState } from 'react'
import { backendProbeUrls, mockDashboardData } from './dashboardData.js'

async function fetchDashboardData() {
  for (const url of backendProbeUrls) {
    try {
      const response = await fetch(url, {
        headers: { Accept: 'application/json' },
      })

      if (!response.ok) {
        throw new Error(`Request failed with status ${response.status}`)
      }

      return await response.json()
    } catch {
      // fall back to mock data until a real backend endpoint is available
    }
  }

  return mockDashboardData
}

const toneClasses = {
  emerald: 'bg-emerald-100 text-emerald-700 ring-1 ring-emerald-200',
  sky: 'bg-sky-100 text-sky-700 ring-1 ring-sky-200',
  violet: 'bg-violet-100 text-violet-700 ring-1 ring-violet-200',
  amber: 'bg-amber-100 text-amber-700 ring-1 ring-amber-200',
  rose: 'bg-rose-100 text-rose-700 ring-1 ring-rose-200',
}

const navItems = [
  { label: 'Overview', active: true },
  { label: 'Pipeline', active: false },
  { label: 'Threats', active: false },
  { label: 'Response', active: false },
  { label: 'Reports', active: false },
]

function App() {
  const [data, setData] = useState(mockDashboardData)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true

    async function loadData() {
      const dashboardData = await fetchDashboardData()

      if (active) {
        setData(dashboardData)
        setLoading(false)
      }
    }

    loadData()

    return () => {
      active = false
    }
  }, [])

  return (
    <div className="flex min-h-screen bg-sky-50 text-sky-900">
      <aside className="sticky top-0 h-screen w-72 shrink-0 border-r border-sky-200 bg-white/80 p-5 backdrop-blur-sm">
        <div className="flex items-center gap-3 border-b border-sky-100 pb-5">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-gradient-to-br from-sky-500 to-sky-300 text-lg font-bold text-white shadow-md shadow-sky-200">
            A
          </div>
          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-sky-500">System</p>
            <h2 className="text-base font-bold text-sky-950">ACDS</h2>
          </div>
        </div>

        <nav className="mt-6 space-y-2">
          {navItems.map(({ label, active }) => (
            <button
              key={label}
              className={`flex w-full items-center justify-between rounded-2xl px-3 py-2.5 text-sm font-medium transition ${
                active
                  ? 'bg-sky-100 text-sky-800 ring-1 ring-sky-200'
                  : 'text-sky-700 hover:bg-sky-50 hover:text-sky-900'
              }`}
            >
              <span>{label}</span>
              {active && <span className="h-2.5 w-2.5 rounded-full bg-sky-500" />}
            </button>
          ))}
        </nav>

        <div className="mt-8 rounded-3xl border border-sky-200 bg-sky-50 p-4">
          <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Runtime</p>
          <div className="mt-4 space-y-3">
            <div className="flex items-center justify-between text-sm">
              <span className="text-sky-700">Status</span>
              <span className="font-semibold text-sky-900">{data.system.status}</span>
            </div>
            <div className="flex items-center justify-between text-sm">
              <span className="text-sky-700">Uptime</span>
              <span className="font-semibold text-sky-900">{data.system.uptime}</span>
            </div>
            <div className="flex items-center justify-between text-sm">
              <span className="text-sky-700">Mode</span>
              <span className="font-semibold text-sky-900">{data.system.mode}</span>
            </div>
          </div>
        </div>

        <div className="mt-8 rounded-3xl border border-sky-200 bg-white p-4">
          <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Threat posture</p>
          <div className="mt-4">
            <div className="mb-2 flex items-center justify-between text-sm">
              <span className="text-sky-700">Containment</span>
              <span className="font-semibold text-sky-900">88%</span>
            </div>
            <div className="h-2.5 rounded-full bg-sky-100">
              <div className="h-full w-[88%] rounded-full bg-sky-500" />
            </div>
          </div>
        </div>
      </aside>

      <main className="flex-1 p-6 lg:p-8">
        <header className="mb-6 flex flex-col gap-4 rounded-[28px] border border-sky-200 bg-white p-5 shadow-sm shadow-sky-100/80 lg:flex-row lg:items-center lg:justify-between">
          <div>
            <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Adaptive cyber defense</p>
            <h1 className="mt-2 text-3xl font-bold text-sky-950">Security command center</h1>
          </div>

          <div className="flex items-center gap-3">
            <span className="rounded-full border border-sky-200 bg-sky-50 px-3 py-1 text-xs font-medium text-sky-700">
              {loading ? 'Syncing…' : `Updated ${data.system.lastUpdated}`}
            </span>
            <button className="rounded-full bg-sky-500 px-4 py-2 text-sm font-semibold text-white transition hover:bg-sky-600">
              Launch simulation
            </button>
          </div>
        </header>

        <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {data.metrics.map(({ label, value, detail }) => (
            <div key={label} className="rounded-[24px] border border-sky-200 bg-white p-4 shadow-sm shadow-sky-100/80">
              <p className="text-[10px] uppercase tracking-[0.18em] text-sky-500">{label}</p>
              <p className="mt-3 text-3xl font-bold text-sky-950">{value}</p>
              <p className="mt-1 text-sm text-sky-600">{detail}</p>
            </div>
          ))}
        </section>

        <section className="mt-6 grid gap-6 xl:grid-cols-[1.2fr_0.8fr]">
          <div className="rounded-[28px] border border-sky-200 bg-white p-5 shadow-sm shadow-sky-100/80">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Threat signal</p>
                <h2 className="mt-2 text-2xl font-bold text-sky-950">Live anomaly score</h2>
              </div>
              <span className="rounded-full bg-sky-100 px-3 py-1 text-xs font-medium text-sky-700 ring-1 ring-sky-200">
                92% risk index
              </span>
            </div>

            <div className="mt-6 rounded-[24px] border border-sky-200 bg-sky-50 p-5">
              <div className="flex items-end justify-between">
                <div>
                  <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Current score</p>
                  <p className="mt-2 text-5xl font-bold text-sky-950">92%</p>
                </div>
                <div className="flex h-14 w-14 items-center justify-center rounded-full bg-sky-500 text-2xl text-white shadow-lg shadow-sky-200">
                  ↑
                </div>
              </div>

              <div className="mt-6">
                <div className="mb-2 flex items-center justify-between text-xs text-sky-600">
                  <span>Network activity</span>
                  <span>7.4k events</span>
                </div>
                <div className="h-3 rounded-full bg-sky-200">
                  <div className="h-full w-[72%] rounded-full bg-sky-500" />
                </div>
              </div>
            </div>

            <div className="mt-6 space-y-3">
              {data.attackScenarios.map(({ name, score, state }) => (
                <div key={name} className="flex items-center justify-between rounded-2xl border border-sky-200 bg-sky-50 px-4 py-3">
                  <div>
                    <p className="text-sm font-semibold text-sky-900">{name}</p>
                    <p className="text-xs text-sky-600">{state}</p>
                  </div>
                  <span className="text-sm font-semibold text-sky-700">{score}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="rounded-[28px] border border-sky-200 bg-white p-5 shadow-sm shadow-sky-100/80">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Response</p>
                <h2 className="mt-2 text-2xl font-bold text-sky-950">Automated actions</h2>
              </div>
              <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-medium text-emerald-700 ring-1 ring-emerald-200">Protected</span>
            </div>

            <div className="mt-6 grid gap-3 sm:grid-cols-2">
              {data.actions.map(({ label, value }) => (
                <div key={label} className="rounded-2xl border border-sky-200 bg-sky-50 p-3">
                  <p className="text-[10px] uppercase tracking-[0.18em] text-sky-500">{label}</p>
                  <p className="mt-2 text-2xl font-bold text-sky-950">{value}</p>
                </div>
              ))}
            </div>

            <div className="mt-6 space-y-3">
              {data.responseTimeline.map(({ type, detail, time }) => (
                <div key={`${type}-${time}`} className="flex items-start justify-between gap-4 rounded-2xl border border-sky-200 bg-sky-50 px-4 py-3">
                  <div>
                    <p className="text-sm font-semibold text-sky-900">{type}</p>
                    <p className="text-xs text-sky-600">{detail}</p>
                  </div>
                  <span className="whitespace-nowrap text-[10px] uppercase tracking-[0.18em] text-sky-500">{time}</span>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className="mt-6 grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
          <div className="rounded-[28px] border border-sky-200 bg-white p-5 shadow-sm shadow-sky-100/80">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Backend modules</p>
                <h2 className="mt-2 text-2xl font-bold text-sky-950">System pipeline</h2>
              </div>
              <span className="rounded-full border border-sky-200 bg-sky-50 px-3 py-1 text-xs font-medium text-sky-700">
                {loading ? 'syncing' : 'online'}
              </span>
            </div>

            <div className="mt-5 space-y-3">
              {data.modules.map(({ name, status, detail, tone }) => (
                <div key={name} className="flex items-center justify-between gap-4 rounded-2xl border border-sky-200 bg-sky-50 px-4 py-3">
                  <div className="min-w-0 flex-1">
                    <div className="flex items-center gap-3">
                      <p className="font-semibold text-sky-900">{name}</p>
                      <span className={`inline-flex rounded-full px-2 py-1 text-[10px] font-medium ${toneClasses[tone]}`}>
                        {status}
                      </span>
                    </div>
                    <p className="mt-1 text-sm text-sky-600">{detail}</p>
                  </div>
                  <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-white text-lg text-sky-700 ring-1 ring-sky-200">✓</div>
                </div>
              ))}
            </div>
          </div>

          <div className="rounded-[28px] border border-sky-200 bg-white p-5 shadow-sm shadow-sky-100/80">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Traffic</p>
                <h2 className="mt-2 text-2xl font-bold text-sky-950">Network map</h2>
              </div>
              <span className="rounded-full bg-sky-100 px-3 py-1 text-xs font-medium text-sky-700 ring-1 ring-sky-200">
                {data.system.lastUpdated}
              </span>
            </div>

            <div className="mt-5 space-y-3">
              {data.signalMap.map(({ source, destination, risk }) => (
                <div key={`${source}-${destination}`} className="flex items-center justify-between rounded-2xl border border-sky-200 bg-sky-50 px-4 py-3">
                  <div>
                    <p className="text-sm font-semibold text-sky-900">{source}</p>
                    <p className="text-xs text-sky-600">→ {destination}</p>
                  </div>
                  <span className="rounded-full border border-sky-200 bg-white px-2.5 py-1 text-xs font-medium text-sky-700">
                    {risk}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </section>
      </main>
    </div>
  )
}

export default App
