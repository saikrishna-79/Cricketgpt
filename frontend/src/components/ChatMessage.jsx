export default function ChatMessage({ role, content }) {
  const isUser = role === "user";

  return (
    <div
      className={`my-2 max-w-xl p-3 rounded-lg ${
        isUser
          ? "bg-blue-600 text-white ml-auto"
          : "bg-white border shadow"
      }`}
    >
      {content}
    </div>
  );
}
