import React from 'react';
import SearchForm from './components/SearchForm';

function App() {
  return (
    <div style={{ padding: '20px', maxWidth: '800px', margin: '0 auto' }}>
      <h1>Leads Scraper</h1>
      <SearchForm />
    </div>
  );
}

export default App;