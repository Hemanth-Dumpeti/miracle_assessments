import TicketItem from "./TicketItem.jsx";

export default function TicketList({ tickets, editingId, onEdit, onRefresh }) {
  if (tickets.length === 0) {
    return (
      <div className="state">
        No tickets to show.{" "}
        <button className="link" onClick={onRefresh}>Reload</button>
      </div>
    );
  }

  return (
    <div className="card scroll">
      <table>
        <thead>
          <tr>
            <th>Ticket ID</th>
            <th>Requester</th>
            <th>Issue</th>
            <th>Category</th>
            <th>Status</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {tickets.map((t) => (
            <TicketItem key={t.id} ticket={t} isEditing={t.id === editingId} onEdit={onEdit} />
          ))}
        </tbody>
      </table>
    </div>
  );
}
