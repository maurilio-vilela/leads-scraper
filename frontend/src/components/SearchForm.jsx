import React, { useState } from 'react';
import axios from 'axios';
import { TextField, Button, Select, MenuItem, FormControl, InputLabel, List, ListItem, ListItemText, CircularProgress } from '@mui/material';

const SearchForm = () => {
  const [keyword, setKeyword] = useState('');
  const [platform, setPlatform] = useState('instagram');
  const [fromDate, setFromDate] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const apiUrl = 'http://localhost:8010/search';  // Mude para 'https://api.dialogix.com.br/search' em produção

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResults([]);
    try {
      const response = await axios.post(apiUrl, {
        keyword,
        platform,
        from_date: fromDate ? new Date(fromDate).toISOString() : null,
      });
      setResults(response.data);
    } catch (err) {
      setError('Erro ao buscar leads: ' + (err.response?.data?.detail || err.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <form onSubmit={handleSubmit}>
        <TextField
          label="Hashtag ou Palavra-chave"
          value={keyword}
          onChange={(e) => setKeyword(e.target.value)}
          fullWidth
          margin="normal"
          required
        />
        <FormControl fullWidth margin="normal">
          <InputLabel>Plataforma</InputLabel>
          <Select value={platform} onChange={(e) => setPlatform(e.target.value)} required>
            <MenuItem value="instagram">Instagram</MenuItem>
            <MenuItem value="tiktok">TikTok</MenuItem>
          </Select>
        </FormControl>
        <TextField
          label="Data Inicial"
          type="date"
          value={fromDate}
          onChange={(e) => setFromDate(e.target.value)}
          fullWidth
          margin="normal"
          InputLabelProps={{ shrink: true }}
        />
        <Button type="submit" variant="contained" color="primary" disabled={loading} fullWidth>
          {loading ? <CircularProgress size={24} /> : 'Buscar Leads'}
        </Button>
      </form>
      {error && <p style={{ color: 'red' }}>{error}</p>}
      {results.length > 0 && (
        <div>
          <h2>Resultados ({results.length}):</h2>
          <List>
            {results.map((lead) => (
              <ListItem key={lead.id}>
                <ListItemText
                  primary={<a href={lead.post_url} target="_blank" rel="noopener noreferrer">{lead.post_url}</a>}
                  secondary={`Usuário: ${lead.user_name} | Interesse: ${lead.interest_level.toFixed(2)} | Comentário: ${lead.comment}`}
                />
              </ListItem>
            ))}
          </List>
        </div>
      )}
    </>
  );
};

export default SearchForm;