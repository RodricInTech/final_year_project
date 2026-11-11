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
      // Fall back to the local mock dataset until the backend endpoint is available.
    }
  }

  return mockDashboardData
}

const toneClasses = {
  emerald: 'bg-emerald-500/15 text-emerald-200 ring-1 ring-emerald-500/30',
  sky: 'bg-sky-500/15 text-sky-200 ring-1 ring-sky-500/30',
  violet: 'bg-violet-500/15 text-violet-200 ring-1 ring-violet-500/30',
  amber: 'bg-amber-500/15 text-amber-200 ring-1 ring-amber-500/30',
  rose: 'bg-rose-500/15 text-rose-200 ring-1 ring-rose-500/30',
}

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
    <div className="min-h-screen bg-sky-50 text-sky-900">
      <header className="mx-auto max-w-7xl px-6 py-6 lg:px-8">
        <nav className="flex items-center justify-between rounded-full border border-sky-200 bg-white/90 px-4 py-3 shadow-sm shadow-sky-100/80 backdrop-blur-md">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-sky-500 to-sky-300 text-lg font-bold text-white">
              A
            </div>
            <div>
              <p className="text-xs font-semibold tracking-[0.22em] text-sky-600 uppercase">
                {data.system.name}
              </p>
            </div>
          </div>

          <div className="hidden items-center gap-8 text-sm text-sky-700 md:flex">
            <a href="#overview" className="transition hover:text-sky-900">Overview</a>
            <a href="#pipeline" className="transition hover:text-sky-900">Pipeline</a>
            <a href="#response" className="transition hover:text-sky-900">Response</a>
          </div>

          <div className="flex items-center gap-3">
            <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-medium text-emerald-700 ring-1 ring-emerald-200">
              {data.system.status}
            </span>
            <button className="rounded-full bg-sky-500 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-sky-600">
              View telemetry
            </button>
          </div>
        </nav>
      </header>

      <main className="mx-auto max-w-7xl px-6 pb-20 lg:px-8">
        <section id="overview" className="py-8 lg:py-12">
          <div className="grid items-center gap-8 lg:grid-cols-[1.2fr_0.8fr]">
            <div>
              <div className="inline-flex items-center rounded-full border border-sky-200 bg-sky-100 px-3 py-1 text-[10px] font-medium tracking-[0.2em] text-sky-700 uppercase">
                Adaptive cyber defense
              </div>

              <h1 className="mt-6 max-w-2xl text-4xl font-bold tracking-tight text-sky-950 sm:text-5xl lg:text-6xl">
                Detect evolving threats before they spread.
              </h1>

              <p className="mt-5 max-w-xl text-lg leading-8 text-sky-700">
                This system combines preprocessing, adaptive thresholding, simulation-based evaluation, and automated incident response to defend resource-constrained environments with minimal overhead.
              </p>

              <div className="mt-8 flex flex-wrap items-center gap-4">
                <button className="rounded-full bg-sky-500 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-600">
                  Start monitoring
                </button>
                <button className="rounded-full border border-sky-200 bg-white px-6 py-3 text-sm font-semibold text-sky-700 transition hover:border-sky-300 hover:text-sky-900">
                  Run simulation
                </button>
              </div>

              <div className="mt-10 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
                {data.metrics.map(({ label, value, detail }) => (
                  <div key={label} className="rounded-2xl border border-sky-100 bg-white p-4 shadow-sm shadow-sky-100/80">
                    <p className="text-[10px] uppercase tracking-[0.18em] text-sky-500">{label}</p>
                    <p className="mt-3 text-2xl font-bold text-sky-950">{value}</p>
                    <p className="mt-1 text-xs text-sky-600">{detail}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="rounded-[32px] border border-sky-200 bg-white p-5 shadow-lg shadow-sky-100/80">
              <div className="flex items-center justify-between rounded-2xl border border-sky-100 bg-sky-50 px-4 py-3">
                <div>
                  <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">System status</p>
                  <p className="mt-1 text-lg font-semibold text-sky-950">{data.system.mode}</p>
                </div>
                <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-medium text-emerald-700 ring-1 ring-emerald-200">
                  {data.system.status}
                </span>
              </div>

              <div className="mt-5 rounded-2xl border border-sky-100 bg-sky-50 p-5">
                <div className="flex items-end justify-between">
                  <div>
                    <p className="text-[10px] uppercase tracking-[0.2em] text-sky-500">Threat score</p>
                    <p className="mt-2 text-4xl font-bold text-sky-950">92%</p>
                  </div>
                  <div className="flex h-12 w-12 items-center justify-center rounded-full bg-sky-500 text-xl text-white">
                    ↑
                  </div>
                </div>

                <div className="mt-6">
                  <div className="mb-2 flex items-center justify-between text-xs text-sky-600">
                    <span>Network activity</span>
                    <span>7.4k events</span>
                  </div>
                  <div className="h-2.5 rounded-full bg-sky-100">
                    <div className="h-full w-[72%] rounded-full bg-gradient-to-r from-sky-500 to-sky-300" />
                  </div>
                </div>
              </div>

              <div className="mt-6 space-y-4">
                {data.attackScenarios.map(({ name, score, state }) => (
                  <div key={name} className="flex items-center justify-between rounded-2xl border border-sky-100 bg-sky-50 px-4 py-3">
                    <div>
                      <p className="text-sm font-semibold text-sky-900">{name}</p>
                      <p className="text-xs text-sky-600">{state}</p>
                    </div>
                    <span className="text-sm font-semibold text-sky-700">{score}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>

        <section id="pipeline" className="py-8 lg:py-14">
          <div className="mb-8 flex items-end justify-between gap-4">
            <div>
              <p className="text-[10px] font-semibold uppercase tracking-[0.22em] text-sky-600">Pipeline</p>
              <h2 className="mt-2 text-3xl font-bold text-sky-950">Backend modules in active use</h2>
            </div>
            <span className="rounded-full border border-sky-200 bg-white px-3 py-1 text-xs font-medium text-sky-700">
              {loading ? 'Syncing…' : `Updated ${data.system.lastUpdated}`}
            </span>
          </div>

          <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
            {data.modules.map(({ name, status, detail, tone }) => (
              <div key={name} className="rounded-3xl border border-sky-200 bg-white p-6 shadow-sm shadow-sky-100/70">
                <div className="flex items-center justify-between gap-3">
                  <div className={`inline-flex items-center rounded-full px-2.5 py-1 text-xs font-medium ${toneClasses[tone]}`}>
                    {status}
                  </div>
                  <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-sky-100 text-lg text-sky-700">✓</div>
                </div>
                <h3 className="mt-5 text-xl font-semibold text-sky-950">{name}</h3>
                <p className="mt-3 text-sm leading-7 text-sky-700">{detail}</p>
              </div>
            ))}
          </div>
        </section>

        <section id="response" className="py-8 lg:py-14">
          <div className="grid gap-8 lg:grid-cols-[1.1fr_0.9fr]">
            <div className="rounded-[28px] border border-sky-200 bg-white p-6 shadow-sm shadow-sky-100/70">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-[10px] uppercase tracking-[0.2em] text-sky-600">Network map</p>
                  <h3 className="mt-2 text-2xl font-bold text-sky-950">Live traffic paths</h3>
                </div>
                <span className="rounded-full bg-sky-100 px-3 py-1 text-xs font-medium text-sky-700 ring-1 ring-sky-200">
                  {data.system.lastUpdated}
                </span>
              </div>

              <div className="mt-6 space-y-3">
                {data.signalMap.map(({ source, destination, risk }) => (
                  <div key={`${source}-${destination}`} className="flex items-center justify-between rounded-2xl border border-sky-100 bg-sky-50 px-4 py-3">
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

            <div className="rounded-[28px] border border-sky-200 bg-sky-50 p-6 shadow-sm shadow-sky-100/70">
              <p className="text-[10px] uppercase tracking-[0.2em] text-sky-600">Response engine</p>
              <h3 className="mt-2 text-2xl font-bold text-sky-950">Automated actions</h3>

              <div className="mt-6 grid gap-3 sm:grid-cols-2">
                {data.actions.map(({ label, value }) => (
                  <div key={label} className="rounded-2xl border border-sky-200 bg-white p-4">
                    <p className="text-xs uppercase tracking-[0.18em] text-sky-500">{label}</p>
                    <p className="mt-2 text-2xl font-bold text-sky-950">{value}</p>
                  </div>
                ))}
              </div>

              <div className="mt-6 space-y-3">
                {data.responseTimeline.map(({ type, detail, time }) => (
                  <div key={`${type}-${time}`} className="flex items-start justify-between gap-4 rounded-2xl border border-sky-200 bg-white px-4 py-3">
                    <div>
                      <p className="text-sm font-semibold text-sky-900">{type}</p>
                      <p className="text-xs text-sky-600">{detail}</p>
                    </div>
                    <span className="whitespace-nowrap text-[10px] uppercase tracking-[0.18em] text-sky-500">{time}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>
      </main>
    </div>
  )
}

export default App
