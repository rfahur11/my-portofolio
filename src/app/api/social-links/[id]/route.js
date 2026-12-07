export const dynamic = "force-dynamic";

import { NextResponse } from "next/server";
import {
  getSocialLinks,
  saveSocialLinks,
  validateSocialPayload,
} from "@/lib/socialLinks";

export async function PUT(request, { params }) {
  try {
    const { id } = await params;
    const body = await request.json();
    const validated = validateSocialPayload(body, { partial: true });

    const existing = await getSocialLinks();
    const index = existing.findIndex((item) => String(item.id) === String(id));
    if (index === -1) {
      return NextResponse.json({ error: "Social link not found" }, { status: 404 });
    }

    const updatedItem = { ...existing[index], ...validated };
    const nextList = [...existing];
    nextList[index] = updatedItem;

    const saved = await saveSocialLinks(nextList);
    return NextResponse.json({ item: updatedItem, items: saved });
  } catch (error) {
    const status =
      error.message.includes("Invalid") ||
      error.message.includes("Unsupported") ||
      error.message.includes("required") ||
      error.message.includes("URL") ||
      error.message.includes("Order")
        ? 400
        : 500;
    return NextResponse.json({ error: error.message }, { status });
  }
}

export async function DELETE(request, { params }) {
  try {
    const { id } = await params;
    const existing = await getSocialLinks();
    const filtered = existing.filter((item) => String(item.id) !== String(id));

    if (filtered.length === existing.length) {
      return NextResponse.json({ error: "Social link not found" }, { status: 404 });
    }

    const saved = await saveSocialLinks(filtered);
    return NextResponse.json({ success: true, items: saved });
  } catch (error) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
