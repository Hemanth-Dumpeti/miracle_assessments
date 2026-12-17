import { useEffect, useState } from "react";
import { createTicket, getTickets, updateTicket } from "./services/ticketApi.js";
import TicketForm from "./components/TicketForm.jsx";
import TicketList from "./components/TicketList.jsx";

export default function App() {
  const [tickets, setTickets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [editingTicket, setEditingTicket] = useState(null);
  const [message, setMessage] = useState(null); // { type: "success" | "error", text }

  async function loadTickets() {
    setLoading(true);
    try {
      setTickets(await getTickets());
    } catch (err) {
      setMessage({ type: "error", text: err.message });
    } finally {
      setLoading(false);
    }
  }

  // Runs once when the page opens
  useEffect(() => {
    loadTickets();
  }, []);

  async function handleSubmit(values) {
    setSubmitting(true);
    setMessage(null);
    try {
      if (editingTicket) {
        await updateTicket(editingTicket.id, values);
        setMessage({ type: "success", text: "Ticket updated successfully!" });
      } else {
        await createTicket(values);
        setMessage({ type: "success", text: "Ticket created successfully!" });
      }
      setEditingTicket(null);
      setTickets(await getTickets()); // refresh the table from the API
      return true;
    } catch (err) {
      setMessage({ type: "error", text: err.message });
      return false;
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="app">
      <header>
        <h1>IT Helpdesk Assistant</h1>
        <p className="subtitle">Create, view and update support tickets.</p>
      </header>

      {message && (
        <div className={`banner ${message.type}`} role="status">
          <span>{message.text}</span>
          <button className="link" onClick={() => setMessage(null)} aria-label="Dismiss">×</button>
        </div>
      )}

      <TicketForm
        editingTicket={editingTicket}
        submitting={submitting}
        onSubmit={handleSubmit}
        onCancel={() => setEditingTicket(null)}
      />

      <h2>All tickets</h2>
      {loading ? (
        <p className="state">Loading tickets...</p>
      ) : (
        <TicketList
          tickets={tickets}
          editingId={editingTicket?.id}
          onEdit={(t) => {
            setMessage(null);
            setEditingTicket(t);
            window.scrollTo({ top: 0, behavior: "smooth" });
          }}
          onRefresh={loadTickets}
        />
      )}
    </div>
  );
}
