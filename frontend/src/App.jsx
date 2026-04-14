import { useState, useEffect } from 'react'
import Papa from 'papaparse'
import './App.css'

function App() {
  const [data, setData] = useState([])
  const [headers, setHeaders] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch('/dataset_espectrometria_al6065.csv')
      .then((response) => {
        if (!response.ok) {
          throw new Error(`HTTP error: ${response.status}`)
        }
        return response.text()
      })
      .then((csvText) => {
        const result = Papa.parse(csvText, {
          header: true,
          skipEmptyLines: true,
        })
        if (result.errors.length > 0) {
          console.warn('CSV parse warnings:', result.errors)
        }
        setHeaders(result.meta.fields || [])
        setData(result.data)
        setLoading(false)
      })
      .catch((err) => {
        setError(err.message)
        setLoading(false)
      })
  }, [])

  if (loading) {
    return <div className="loading">Loading spectrometry data...</div>
  }

  if (error) {
    return <div className="error">Error loading data: {error}</div>
  }

  return (
    <div className="app-container">
      <h1>Spectrometry Data - Alloy Al 6065</h1>
      <p className="subtitle">
        Loaded from <code>data/raw/dataset_espectrometria_al6065.csv</code>
      </p>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              {headers.map((header) => (
                <th key={header}>{header}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {data.map((row, rowIndex) => (
              <tr key={rowIndex}>
                {headers.map((header) => (
                  <td key={`${rowIndex}-${header}`}>{row[header]}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <p className="row-count">
        Showing {data.length} rows and {headers.length} columns
      </p>
    </div>
  )
}

export default App
