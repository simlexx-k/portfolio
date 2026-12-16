import { ImageResponse } from "next/og";
import { person } from "@/resources/content";

export const runtime = "nodejs";

export async function GET(request: Request) {
  const title = (new URL(request.url).searchParams.get("title") || "Portfolio").slice(0, 110);
  return new ImageResponse(
    <div style={{ display: "flex", flexDirection: "column", justifyContent: "space-between", width: "100%", height: "100%", background: "#0d1d2b", color: "#f3f6f7", padding: 70 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 22, fontSize: 30 }}>
        <div style={{ display: "flex", justifyContent: "center", alignItems: "center", background: "#0e3444", color: "#8ce9ef", borderRadius: 16, width: 82, height: 82, fontWeight: 700 }}>SK</div>
        {person.name}
      </div>
      <div style={{ display: "flex", fontSize: 62, lineHeight: 1.14, fontWeight: 700 }}>{title}</div>
      <div style={{ display: "flex", color: "#8ce9ef", fontSize: 28 }}>{person.role}</div>
    </div>,
    { width: 1200, height: 630 },
  );
}
