import React, { useState } from 'react';
import Chat from './Chat';
import Admin from './Admin';
import { MessageSquare, Settings, Home } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('chat');

  return (
    <div className="app-container">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="logo">
          <Home size={28} color="#3b82f6" />
          <span>LuxeEstates</span>
        </div>
        <div className="nav-links">
          <div 
            className={`nav-item ${activeTab === 'chat' ? 'active' : ''}`}
            onClick={() => setActiveTab('chat')}
          >
            <MessageSquare size={20} />
            Assistant Chat
          </div>
          <div 
            className={`nav-item ${activeTab === 'admin' ? 'active' : ''}`}
            onClick={() => setActiveTab('admin')}
          >
            <Settings size={20} />
            Data Management
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="main-content">
        {activeTab === 'chat' ? <Chat /> : <Admin />}
      </div>
    </div>
  );
}

export default App;
