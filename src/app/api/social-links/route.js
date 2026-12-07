export const dynamic = "force-dynamic";

import { NextResponse } from "next/server";
import {
  getSocialLinks,
  saveSocialLinks,
  validateSocialPayload,
} from "@/lib/socialLinks";

export async function GET() {
  try {
    const links = await getSocialLinks();
    return NextResponse.json(links);
  } catch (error) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}

export async function POST(request) {
  try {
    const body = await request.json();
    const validated = validateSocialPayload(body);
    const existing = await getSocialLinks();

    const maxOrder = existing.reduce((max, item) => Math.max(max, item.order ?? 0), 0);
    const newItem = {
      id: `social-${Date.now()}`,
      platform: validated.platform,
      label: validated.label,
      url: validated.url,
      order: validated.order ?? maxOrder + 1,
      isActive: validated.isActive ?? true,
    };

    const updated = await saveSocialLinks([...existing, newItem]);
    return NextResponse.json({ item: newItem, items: updated }, { status: 201 });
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

export async function PUT(request) {
  try {
    const body = await request.json();
    if (!Array.isArray(body?.orders)) {
      return NextResponse.json(
        { error: "orders array is required" },
        { status: 400 }
      );
    }

    const orderMap = new Map();
    for (const entry of body.orders) {
      if (!entry?.id || !Number.isFinite(Number(entry.order))) {
        return NextResponse.json(
          { error: "Each order entry requires id and numeric order" },
          { status: 400 }
        );
      }
      orderMap.set(String(entry.id), Number(entry.order));
    }

    const existing = await getSocialLinks();
    const updated = await saveSocialLinks(
      existing.map((item) =>
        orderMap.has(String(item.id))
          ? { ...item, order: orderMap.get(String(item.id)) }
          : item
      )
    );

    return NextResponse.json(updated);
  } catch (error) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
