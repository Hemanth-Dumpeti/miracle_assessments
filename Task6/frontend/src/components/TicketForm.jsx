
import { useEffect, useState } from "react";

export const CATEGORIES = ["Network", "Hardware", "Software"];
export const STATUSES = ["Open", "In Progress", "Resolved"];

const EMPTY = {
  ticket_id: "",
  requester: "",
  issue: "",
  category: "Network",
  status: "Open",
};

export default function TicketForm({
  editingTicket,
  submitting,
  onSubmit,
  onCancel,
}) {
  const [values, setValues] = useState(EMPTY);
  const [errors, setErrors] = useState({});

  useEffect(() => {
    setValues(editingTicket
      ? {
          ...EMPTY,
          ...editingTicket,
          ticket_id: editingTicket.ticket_id ?? editingTicket.id,
        }
      : EMPTY
    );
    setErrors({});
  }, [editingTicket]);

  const change = (field) => (e) => {
    setValues((v) => ({
      ...v,
      [field]: e.target.value,
    }));
  };

  async function handleSubmit(e) {
    e.preventDefault();

    const found = {};

    if (!editingTicket && !values.ticket_id.trim()) {
      found.ticket_id = "Ticket ID is required";
    }

    if (!values.requester.trim()) {
      found.requester = "Customer name is required";
    }

    if (!values.issue.trim()) {
      found.issue = "Issue is required";
    }

    setErrors(found);

    if (Object.keys(found).length) return;

    const ok = await onSubmit({
      ...values,
      ticket_id: values.ticket_id.trim(),
      requester: values.requester.trim(),
      issue: values.issue.trim(),
    });

    if (ok && !editingTicket) {
      setValues(EMPTY);
    }
  }

  return (
    <form className="card form" onSubmit={handleSubmit} noValidate>
      <h2>
        {editingTicket ? "Edit Ticket" : "Create a Ticket"}
      </h2>

      <div className="grid">
        {!editingTicket && (
          <label>
            Ticket ID
            <input
              value={values.ticket_id}
              onChange={change("ticket_id")}
              placeholder="HD-011"
            />
            {errors.ticket_id && (
              <span className="err">{errors.ticket_id}</span>
            )}
          </label>
        )}

        <label>
          Customer Name
          <input
            value={values.requester}
            onChange={change("requester")}
            placeholder="Emily Carter"
          />
          {errors.requester && (
            <span className="err">{errors.requester}</span>
          )}
        </label>

        <label>
          Issue
          <input
            value={values.issue}
            onChange={change("issue")}
            placeholder="Wi-Fi not connecting"
          />
          {errors.issue && (
            <span className="err">{errors.issue}</span>
          )}
        </label>

        <label>
          Category
          <select
            value={values.category}
            onChange={change("category")}
          >
            {CATEGORIES.map((c) => (
              <option key={c} value={c}>{c}</option>
            ))}
          </select>
        </label>

        <label>
          Status
          <select
            value={values.status}
            onChange={change("status")}
          >
            {STATUSES.map((s) => (
              <option key={s} value={s}>{s}</option>
            ))}
          </select>
        </label>
      </div>

      <div className="row">
        <button
          type="submit"
          className="btn primary"
          disabled={submitting}
        >
          {submitting
            ? "Saving..."
            : editingTicket
              ? "Update Ticket"
              : "Create Ticket"}
        </button>

        {editingTicket && (
          <button
            type="button"
            className="btn"
            onClick={onCancel}
            disabled={submitting}
          >
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}
