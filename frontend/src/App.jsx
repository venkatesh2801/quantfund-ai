import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Dashboard from './pages/Dashboard'
import FundAnalysis from './pages/FundAnalysis'
import FundComparison from './pages/FundComparison'
import Questionnaire from './pages/Questionnaire'
import Recommendations from './pages/Recommendations'
import Simulator from './pages/Simulator'

function App() {
  return (
    <div className="flex min-h-screen bg-[#0f172a]">
      <Navbar />
      <main className="flex-1 ml-64 p-6 overflow-auto">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/analysis" element={<FundAnalysis />} />
          <Route path="/compare" element={<FundComparison />} />
          <Route path="/questionnaire" element={<Questionnaire />} />
          <Route path="/recommendations" element={<Recommendations />} />
          <Route path="/simulator" element={<Simulator />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
