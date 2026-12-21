import React, { useState } from 'react';

// Helper to linkify URLs in text and label as external
function linkify(text) {
  if (!text) return '';
  const urlRegex = /(https?:\/\/[^\s]+)/g;
  return text.split(urlRegex).map((part, i) => {
    if (part.match(urlRegex)) {
      return (
        <a key={i} href={part} target="_blank" rel="noopener noreferrer" style={{ color: '#1976d2', textDecoration: 'underline' }}>
          {part} <span style={{ fontSize: '0.85em', color: '#888' }}>[external link]</span>
        </a>
      );
    }
    return part;
  });
}

function App() {
  const [city, setCity] = useState('');
  const [radius, setRadius] = useState(50);
  const [keywords, setKeywords] = useState('');
  const [news, setNews] = useState(null);
  const [twitter, setTwitter] = useState(null);
  const [facebook, setFacebook] = useState(null);
  const [instagram, setInstagram] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setNews(null);
    setTwitter(null);
    setFacebook(null);
    setInstagram(null);
    try {
      const response = await fetch('/api/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          location: { city },
          radius: Number(radius),
          keywords: keywords.split(',').map(k => k.trim()).filter(Boolean)
        })
      });
      if (!response.ok) throw new Error('API error');
      const data = await response.json();
      setNews(data.news);
      setTwitter(data.twitter);
      setFacebook(data.facebook);
      setInstagram(data.instagram);
    } catch (err) {
      setError('Failed to fetch news or tweets.');
    } finally {
      setLoading(false);
    }
  };

  const renderResults = (section) => (
    <div style={{ marginBottom: 32 }}>
      <h3 style={{ color: '#03bfb5' }}>{section.source} ({section.count})</h3>
      {section.error === 'service_discontinued' && (
        <p role="status">The Twitter search service has shut down. Results may be incomplete.</p>
      )}
      <ul style={{ listStyle: 'none', padding: 0 }}>
        {section.results.map((item, idx) => (
          <li key={idx} style={{ marginBottom: 24, paddingBottom: 12, borderBottom: '1px solid #eee', background: '#fff', borderRadius: 8, boxShadow: '0 1px 4px #03bfb510', padding: 16 }}>
            {/* For news */}
            {section.source === 'Google News' && (
              <>
                <div style={{ fontWeight: 'bold', fontSize: '1.1em' }}>{item.title}</div>
                {item.published && (
                  <div style={{ color: '#555', fontSize: '0.95em', margin: '4px 0' }}>{item.published}</div>
                )}
                {item.summary && (
                  <div style={{ margin: '6px 0' }}>{item.summary}</div>
                )}
                {item.url && (
                  <div>
                    <a href={item.url} target="_blank" rel="noopener noreferrer" style={{ color: '#03bfb5', fontWeight: 600 }}>Read full article</a>
                  </div>
                )}
              </>
            )}
            {/* For Twitter */}
            {section.source === 'Twitter' && (
              <>
                <div style={{ fontSize: '1.05em', marginBottom: 6 }}>{item.text && linkify(item.text)}</div>
                {item.user && (
                  <div style={{ color: '#555', fontSize: '0.95em', margin: '2px 0 4px 0' }}>@{item.user}</div>
                )}
                {item.created_at && (
                  <div style={{ color: '#888', fontSize: '0.9em', marginBottom: 6 }}>{item.created_at}</div>
                )}
                {item.url && (
                  <div>
                    <a href={item.url} target="_blank" rel="noopener noreferrer" style={{ color: '#03bfb5', fontWeight: 600 }}>Read full article</a>
                  </div>
                )}
              </>
            )}
            {/* For Facebook */}
            {section.source === 'Facebook' && (
              <>
                <div style={{ fontSize: '1.05em', marginBottom: 6 }}>{item.text && linkify(item.text)}</div>
                {item.user && (
                  <div style={{ color: '#555', fontSize: '0.95em', margin: '2px 0 4px 0' }}>
                    {item.user.profilePic && (
                      <img src={item.user.profilePic} alt="Profile" style={{ width: 20, height: 20, borderRadius: '50%', marginRight: 6, verticalAlign: 'middle' }} />
                    )}
                    <strong>{item.user.name || item.user}</strong>
                    {item.pageName && item.pageName !== item.user.name && (
                      <span> - {item.pageName}</span>
                    )}
                  </div>
                )}
                {item.time && (
                  <div style={{ color: '#888', fontSize: '0.9em', marginBottom: 6 }}>{new Date(item.time).toLocaleString()}</div>
                )}
                {item.likes && (
                  <div style={{ color: '#666', fontSize: '0.9em', marginBottom: 4 }}>
                    👍 {item.likes} likes {item.comments ? `• 💬 ${item.comments} comments` : ''} {item.shares ? `• 🔄 ${item.shares} shares` : ''}
                  </div>
                )}
                {item.media && item.media.length > 0 && (
                  <div style={{ marginBottom: 6 }}>
                    {item.media.slice(0, 3).map((media, idx) => (
                      media.thumbnail && (
                        <img key={idx} src={media.thumbnail} alt="Post media" style={{ width: 80, height: 80, objectFit: 'cover', marginRight: 6, borderRadius: 4 }} />
                      )
                    ))}
                  </div>
                )}
                {item.url && (
                  <div>
                    <a href={item.url} target="_blank" rel="noopener noreferrer" style={{ color: '#03bfb5', fontWeight: 600 }}>View Facebook Post</a>
                  </div>
                )}
              </>
            )}
            {/* For Instagram */}
            {section.source === 'Instagram' && (
              <>
                {item.image && (
                  <div style={{ marginBottom: 8 }}>
                    <img src={item.image} alt="Instagram post" style={{ maxWidth: '100%', borderRadius: 8 }} />
                  </div>
                )}
                <div style={{ fontSize: '1.05em', marginBottom: 6 }}>{item.caption}</div>
                {item.likes !== undefined && (
                  <span style={{ color: '#03bfb5', fontWeight: 600, marginRight: 12 }}>♥ {item.likes}</span>
                )}
                {item.comments !== undefined && (
                  <span style={{ color: '#03bfb5', fontWeight: 600 }}>💬 {item.comments}</span>
                )}
                {item.timestamp && (
                  <div style={{ color: '#888', fontSize: '0.9em', margin: '6px 0' }}>{item.timestamp}</div>
                )}
                {item.url && (
                  <div>
                    <a href={item.url} target="_blank" rel="noopener noreferrer" style={{ color: '#03bfb5', fontWeight: 600 }}>View on Instagram</a>
                  </div>
                )}
              </>
            )}
          </li>
        ))}
      </ul>
    </div>
  );

  return (
    <div style={{ maxWidth: 700, margin: '2rem auto', fontFamily: 'sans-serif', background: '#fff', borderRadius: 12, boxShadow: '0 2px 16px #03bfb540', padding: 32 }}>
      <h2 style={{ color: '#03bfb5', textAlign: 'center', marginBottom: 32 }}>Jalvigyaan News Search</h2>
      <form onSubmit={handleSubmit} style={{ marginBottom: 32, background: '#f8f8f8', borderRadius: 8, padding: 20, boxShadow: '0 1px 6px #03bfb520' }}>
        <div style={{ marginBottom: 16 }}>
          <label style={{ color: '#03bfb5', fontWeight: 600 }}>City: <input value={city} onChange={e => setCity(e.target.value)} required style={{ marginLeft: 8, padding: 6, borderRadius: 4, border: '1px solid #03bfb5', outline: 'none' }} /></label>
        </div>
        <div style={{ marginBottom: 16 }}>
          <label style={{ color: '#03bfb5', fontWeight: 600 }}>Radius (km): <input type="number" value={radius} onChange={e => setRadius(e.target.value)} min="1" style={{ marginLeft: 8, padding: 6, borderRadius: 4, border: '1px solid #03bfb5', outline: 'none' }} /></label>
        </div>
        <div style={{ marginBottom: 16 }}>
          <label style={{ color: '#03bfb5', fontWeight: 600 }}>Keywords (comma separated): <input value={keywords} onChange={e => setKeywords(e.target.value)} style={{ marginLeft: 8, padding: 6, borderRadius: 4, border: '1px solid #03bfb5', outline: 'none' }} /></label>
        </div>
        <button type="submit" disabled={loading} style={{ background: '#03bfb5', color: '#fff', border: 'none', borderRadius: 6, padding: '10px 28px', fontWeight: 700, fontSize: 16, marginTop: 8, cursor: 'pointer', boxShadow: '0 1px 4px #03bfb540' }}>Search</button>
      </form>
      {loading && <div style={{ color: '#03bfb5', textAlign: 'center' }}>Loading...</div>}
      {error && <div style={{ color: 'red', textAlign: 'center' }}>{error}</div>}
      {news && renderResults(news)}
      {twitter && renderResults(twitter)}
      {facebook && renderResults(facebook)}
      {instagram && renderResults(instagram)}
    </div>
  );
}

export default App;
