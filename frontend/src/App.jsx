const stats = [
  { label: 'Threats blocked', value: '24.8k', detail: 'last 24 hours' },
  { label: 'Models active', value: '12', detail: 'AI detectors' },
  { label: 'Response time', value: '0.8s', detail: 'average' },
]

const alerts = [
  { name: 'Endpoint scan', value: '312', tone: 'bg-sky-500' },
  { name: 'Credential checks', value: '118', tone: 'bg-sky-300' },
  { name: 'Policy drift', value: '27', tone: 'bg-sky-100' },
]

const features = [
  {
    title: 'Adaptive detection',
    text: 'Continuously learns from evolving traffic patterns to catch anomalies before they spread.',
  },
  {
    title: 'Threat triage',
    text: 'Prioritizes risky events with smart scoring so your team focuses on the incidents that matter most.',
  },
  {
    title: 'Live response',
    text: 'Automates actions such as isolation, verification, and alert routing to reduce time to containment.',
  },
]

const network = [
  { source: 'API Gateway', destination: 'Analytics Cluster', risk: 'High' },
  { source: 'Admin Panel', destination: 'Identity Service', risk: 'Medium' },
  { source: 'Internal Edge', destination: 'Data Lake', risk: 'Low' },
]

function App() {
  return (
    <div className="min-h-screen bg-sky-50 text-sky-950">
      <header className="mx-auto max-w-7xl px-6 py-6 lg:px-8">
        <nav className="flex items-center justify-between rounded-full border border-sky-200 bg-white/80 px-4 py-3 shadow-sm backdrop-blur-sm">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-sky-600 text-lg font-bold text-white">
              S
            </div>
            <div>
              <p className="text-sm font-semibold tracking-[0.18em] text-sky-500 uppercase">
                SkyWatch
              </p>
            </div>
          </div>

          <div className="hidden items-center gap-8 text-sm text-sky-700 md:flex">
            <a href="#overview" className="transition hover:text-sky-900">
              Overview
            </a>
            <a href="#features" className="transition hover:text-sky-900">
              Features
            </a>
            <a href="#intel" className="transition hover:text-sky-900">
              Intelligence
            </a>
          </div>

          <button className="rounded-full bg-sky-600 px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-sky-700">
            Launch dashboard
          </button>
        </nav>
      </header>

      <main className="mx-auto max-w-7xl px-6 pb-20 lg:px-8">
        <section id="overview" className="py-8 lg:py-12">
          <div className="grid items-center gap-10 lg:grid-cols-2">
            <div>
              <div className="inline-flex items-center rounded-full border border-sky-200 bg-white px-3 py-1 text-xs font-medium tracking-[0.2em] text-sky-700 uppercase">
                Live AI network protection
              </div>

              <h1 className="mt-6 max-w-xl text-4xl font-bold tracking-tight text-sky-950 sm:text-5xl lg:text-6xl">
                See threats before they reach your systems.
              </h1>

              <p className="mt-5 max-w-xl text-lg leading-8 text-sky-700">
                Monitor behavior, detect suspicious activity, and automate your response with a focused security command center built for speed and clarity.
              </p>

              <div className="mt-8 flex flex-wrap items-center gap-4">
                <button className="rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-700">
                  Start monitoring
                </button>
                <button className="rounded-full border border-sky-200 bg-white px-6 py-3 text-sm font-semibold text-sky-700 transition hover:border-sky-300 hover:text-sky-900">
                  View report
                </button>
              </div>

              <div className="mt-10 grid gap-4 sm:grid-cols-3">
                {stats.map(({ label, value, detail }) => (
                  <div key={label} className="rounded-2xl border border-sky-200 bg-white p-4 shadow-sm">
                    <p className="text-xs uppercase tracking-[0.18em] text-sky-500">{label}</p>
                    <p className="mt-3 text-2xl font-bold text-sky-900">{value}</p>
                    <p className="mt-1 text-xs text-sky-600">{detail}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="relative">
              <div className="rounded-[30px] border border-sky-200 bg-white p-5 shadow-soft">
                <div className="flex items-center justify-between rounded-2xl border border-sky-100 bg-sky-50 px-4 py-3">
                  <div>
                    <p className="text-xs uppercase tracking-[0.2em] text-sky-500">System health</p>
                    <p className="mt-1 text-lg font-semibold text-sky-900">Protected</p>
                  </div>
                  <span className="rounded-full bg-sky-100 px-3 py-1 text-xs font-medium text-sky-700">
                    Healthy
                  </span>
                </div>

                <div className="mt-5 rounded-2xl border border-sky-100 bg-sky-50 p-5">
                  <div className="flex items-end justify-between">
                    <div>
                      <p className="text-xs uppercase tracking-[0.22em] text-sky-500">Threat score</p>
                      <p className="mt-2 text-4xl font-bold text-sky-950">92%</p>
                    </div>
                    <div className="flex h-12 w-12 items-center justify-center rounded-full bg-sky-600 text-xl text-white">
                      ↑
                    </div>
                  </div>

                  <div className="mt-6">
                    <div className="mb-2 flex items-center justify-between text-xs text-sky-600">
                      <span>Network activity</span>
                      <span>7.4k events</span>
                    </div>
                    <div className="h-2.5 rounded-full bg-sky-100">
                      <div className="h-full w-[72%] rounded-full bg-sky-500"></div>
                    </div>
                  </div>
                </div>

                <div className="mt-6 space-y-4">
                  {alerts.map(({ name, value, tone }) => (
                    <div key={name} className="flex items-center justify-between rounded-2xl border border-sky-100 bg-white px-4 py-3">
                      <div className="flex items-center gap-3">
                        <span className={`h-2.5 w-2.5 rounded-full ${tone}`}></span>
                        <span className="text-sm font-medium text-sky-800">{name}</span>
                      </div>
                      <span className="text-sm font-semibold text-sky-900">{value}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </section>

        <section id="features" className="py-8 lg:py-14">
          <div className="mb-8 flex items-end justify-between gap-4">
            <div>
              <p className="text-xs font-semibold uppercase tracking-[0.22em] text-sky-500">Features</p>
              <h2 className="mt-2 text-3xl font-bold text-sky-950">Built for fast decisions</h2>
            </div>
          </div>

          <div className="grid gap-5 md:grid-cols-3">
            {features.map(({ title, text }) => (
              <div key={title} className="rounded-3xl border border-sky-200 bg-white p-6 shadow-sm">
                <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-2xl bg-sky-100 text-lg text-sky-700">
                  ✓
                </div>
                <h3 className="text-xl font-semibold text-sky-900">{title}</h3>
                <p className="mt-3 text-sm leading-7 text-sky-700">{text}</p>
              </div>
            ))}
          </div>
        </section>

        <section id="intel" className="py-8 lg:py-14">
          <div className="grid gap-8 lg:grid-cols-[1.1fr_0.9fr]">
            <div className="rounded-[28px] border border-sky-200 bg-white p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-xs uppercase tracking-[0.2em] text-sky-500">Live feed</p>
                  <h3 className="mt-2 text-2xl font-bold text-sky-950">Threat map</h3>
                </div>
                <span className="rounded-full bg-sky-100 px-3 py-1 text-xs font-medium text-sky-700">
                  Updated 2 mins ago
                </span>
              </div>

              <div className="mt-6 space-y-3">
                {network.map(({ source, destination, risk }) => (
                  <div key={source} className="flex items-center justify-between rounded-2xl border border-sky-100 bg-sky-50 px-4 py-3">
                    <div>
                      <p className="text-sm font-semibold text-sky-900">{source}</p>
                      <p className="text-xs text-sky-600">→ {destination}</p>
                    </div>
                    <span className="rounded-full bg-white px-2.5 py-1 text-xs font-medium text-sky-700 border border-sky-200">
                      {risk}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="rounded-[28px] border border-sky-200 bg-sky-100 p-6">
              <p className="text-xs uppercase tracking-[0.2em] text-sky-600">Response</p>
              <h3 className="mt-2 text-2xl font-bold text-sky-900">Security summary</h3>

              <div className="mt-6 rounded-3xl bg-white p-5 shadow-sm">
                <div className="flex items-center justify-between">
                  <span className="text-sm text-sky-600">Containment score</span>
                  <span className="text-2xl font-bold text-sky-950">88%</span>
                </div>
                <div className="mt-4 h-2.5 rounded-full bg-sky-100">
                  <div className="h-full w-[88%] rounded-full bg-sky-500"></div>
                </div>
              </div>

              <div className="mt-6 space-y-3 text-sm text-sky-800">
                <div className="rounded-2xl bg-white px-4 py-3">3 suspicious accounts reviewed</div>
                <div className="rounded-2xl bg-white px-4 py-3">2 endpoints isolated automatically</div>
                <div className="rounded-2xl bg-white px-4 py-3">1 escalation sent to security ops</div>
              </div>
            </div>
          </div>
        </section>
      </main>
    </div>
  )
}

export default App
