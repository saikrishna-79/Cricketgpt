import { useState } from "react";

export default function ChatInput({ onSend }) {
  const [text, setText] = useState("");

  const submit = () => {
    if (!text.trim()) return;
    onSend(text);
    setText("");
  };

  return (
    <div className="flex gap-2 p-4 bg-white border-t">
      <input
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Ask something about cricket..."
        className="flex-1 p-2 border rounded"
      />
      <button
        onClick={submit}
        className="bg-blue-600 text-white px-4 py-2 rounded"
      >
        Send
      </button>
    </div>
  );
}
