import { NavLink } from 'react-router-dom'

const links = [
  { to: '/', label: 'Dashboard', icon: '📊' },
  { to: '/analysis', label: 'Fund Analysis', icon: '🔍' },
  { to: '/compare', label: 'Compare Funds', icon: '⚖️' },
  { to: '/questionnaire', label: 'Risk Profile', icon: '📝' },
  { to: '/recommendations', label: 'Recommendations', icon: '💡' },
  { to: '/simulator', label: 'Simulator', icon: '📈' },
]

export default function Navbar() {
  return (
    <aside className="fixed left-0 top-0 h-screen w-64 bg-[#1e293b] border-r border-slate-700 flex flex-col z-50">
      <div className="p-6 border-b border-slate-700">
        <h1 className="text-xl font-bold bg-gradient-to-r from-indigo-400 to-purple-400 bg-clip-text text-transparent">
          QuantFund AI
        </h1>
        <p className="text-xs text-slate-400 mt-1">Intelligent Fund Analysis</p>
      </div>
      <nav className="flex-1 p-4 space-y-1">
        {links.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            end={link.to === '/'}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all duration-200 ${
                isActive
                  ? 'bg-indigo-500/20 text-indigo-300 border border-indigo-500/30'
                  : 'text-slate-400 hover:bg-slate-700/50 hover:text-slate-200'
              }`
            }
          >
            <span className="text-lg">{link.icon}</span>
            {link.label}
          </NavLink>
        ))}
      </nav>
      <div className="p-4 border-t border-slate-700">
        <p className="text-xs text-slate-500 text-center">© 2025 QuantFund AI</p>
      </div>
    </aside>
  )
}
