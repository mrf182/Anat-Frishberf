import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Home from './pages/marketing-page/MarketingPage'
import Dashboard from './pages/dashboard/Dashboard'
import Blog from './pages/blog/Blog'
import SignUp from './pages/sign-up/SignUp'
import SignIn from './pages/sign-in/SignIn'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/blog" element={<Blog />} />
        <Route path="/signup" element={<SignUp />} />
        <Route path="/signin" element={<SignIn />} />
      </Routes>
    </Router>
  )
}

export default App
