import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [code, setCode] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const analyzeCode = async () => {
    if (!code.trim()) {
      alert("Please enter some Python code.");
      return;
    }

    setLoading(true);
    setResult(null);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/analyze-code",
        {
          code,
          language: "python",
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error(error);

      alert(
        "Backend is not running or API connection failed.\n\nPlease start the backend server."
      );
    }

    setLoading(false);
  };

  const clearCode = () => {
    setCode("");
    setResult(null);
  };

  const copyReview = () => {
    if (result?.ai_review) {
      navigator.clipboard.writeText(result.ai_review);
      alert("✅ AI Review Copied Successfully!");
    }
  };

  return (
    <div className="container">

      <h1>🚀 CodePilot AI</h1>

      <p className="subtitle">
        AI Powered Python Code Review Assistant
      </p>

      <div className="project-info">

        <h3>Project Features</h3>

        <ul>
          <li>✅ Python Syntax Checker</li>
          <li>✅ Code Complexity Analysis</li>
          <li>✅ AI Code Review (Gemini)</li>
          <li>✅ Copy AI Review</li>
          <li>✅ Clean Beginner Friendly UI</li>
        </ul>

      </div>

      <textarea
        placeholder="Paste your Python code here..."
        value={code}
        onChange={(e) => setCode(e.target.value)}
      />

      <div className="button-group">

        <button
          onClick={analyzeCode}
          disabled={loading}
        >
          {loading ? "🔄 Analyzing..." : "🚀 Analyze Code"}
        </button>

        <button
          onClick={clearCode}
        >
          🗑 Clear
        </button>

      </div>

      {/* ========================= */}
      {/* Syntax Error Box */}
      {/* ========================= */}

      {result?.has_error && (

        <div
          className="result"
          style={{
            border: "2px solid #ef4444",
            background: "#2b0b0b"
          }}
        >

          <h2>❌ Syntax Error Detected</h2>

          <p>
            <strong>Error :</strong> {result.error_message}
          </p>

          <p>
            <strong>Line Number :</strong> {result.line_number}
          </p>

          <p>
            Please fix the syntax error and analyze again.
          </p>

        </div>

      )}

      {/* ========================= */}
      {/* Success Result */}
      {/* ========================= */}

      {result && !result.has_error && (

        <div className="result">

          <h2>📄 Analysis Report</h2>

          <p>
            <strong>Status :</strong> {result.status}
          </p>

          <hr />

          <h3>📊 Complexity Analysis</h3>

          <p><strong>Lines :</strong> {result.complexity.lines}</p>

          <p><strong>Functions :</strong> {result.complexity.functions}</p>

          <p><strong>Classes :</strong> {result.complexity.classes}</p>

          <p><strong>Loops :</strong> {result.complexity.loops}</p>

          <p><strong>If Statements :</strong> {result.complexity.if_statements}</p>

          <p>
            <strong>Complexity Score :</strong>{" "}
            {result.complexity.complexity_score}/10
          </p>

          <hr />

          <h3>🤖 AI Review</h3>

          <pre>{result.ai_review}</pre>

          <button
            onClick={copyReview}
            style={{
              marginTop: "20px",
              background: "#22c55e",
              color: "white",
            }}
          >
            📋 Copy AI Review
          </button>

        </div>

      )}

    </div>
  );
}

export default App;