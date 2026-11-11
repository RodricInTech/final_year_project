export const backendProbeUrls = [
  '/api/system-status',
  'http://localhost:5000/api/system-status',
  'http://localhost:8000/api/system-status',
]

export const mockDashboardData = {
  system: {
    name: 'Adaptive Cyber Defense System',
    status: 'Operational',
    mode: 'Full pipeline',
    uptime: '14h 32m',
    lastUpdated: '2 mins ago',
  },
  metrics: [
    { label: 'Threats blocked', value: '24.8k', detail: 'last 24 hours' },
    { label: 'Model accuracy', value: '96.4%', detail: 'weighted F1' },
    { label: 'Detection latency', value: '0.8s', detail: 'avg response' },
    { label: 'Adaptive drift', value: 'Low', detail: 'concept drift' },
  ],
  modules: [
    {
      name: 'Data preprocessing',
      status: 'Healthy',
      detail: 'Feature cleaning and normalization for NSL-KDD / CIC-IDS2017.',
      tone: 'emerald',
    },
    {
      name: 'Detection models',
      status: 'Training',
      detail: 'Random Forest, Decision Tree, KNN, and Isolation Forest in evaluation.',
      tone: 'sky',
    },
    {
      name: 'Adaptive detector',
      status: 'Active',
      detail: 'Dynamic thresholding adjusts to changing attack patterns in real time.',
      tone: 'violet',
    },
    {
      name: 'Attack simulation',
      status: 'Running',
      detail: 'DoS, Probe, R2L, and U2R scenarios are being replayed for validation.',
      tone: 'amber',
    },
    {
      name: 'Response engine',
      status: 'Protected',
      detail: 'IP blocking, alert generation, escalation, and firewall updates are enabled.',
      tone: 'rose',
    },
  ],
  signalMap: [
    { source: 'API Gateway', destination: 'Analytics Cluster', risk: 'High' },
    { source: 'Admin Panel', destination: 'Identity Service', risk: 'Medium' },
    { source: 'Internal Edge', destination: 'Data Lake', risk: 'Low' },
    { source: 'User VPN', destination: 'Core Services', risk: 'High' },
  ],
  actions: [
    { label: 'Suspicious IPs flagged', value: '18' },
    { label: 'Endpoints isolated', value: '4' },
    { label: 'Alerts escalated', value: '3' },
    { label: 'Firewall rules updated', value: '12' },
  ],
  responseTimeline: [
    { type: 'Block IP', detail: '10.42.17.8 · SYN flood pattern', time: 'Now' },
    { type: 'Generate alert', detail: 'Probe attempt on admin portal', time: '4 min ago' },
    { type: 'Notify analyst', detail: 'Unauthorized access event', time: '9 min ago' },
    { type: 'Isolate endpoint', detail: 'Host 192.168.0.14 quarantined', time: '12 min ago' },
  ],
  attackScenarios: [
    { name: 'DoS', score: '94.2%', state: 'High confidence' },
    { name: 'Probe', score: '89.7%', state: 'Triggered' },
    { name: 'R2L', score: '85.4%', state: 'Under review' },
    { name: 'U2R', score: '91.1%', state: 'Escalated' },
  ],
}
