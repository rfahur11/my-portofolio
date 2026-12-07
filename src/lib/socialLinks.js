import { getSetting, updateSetting } from "@/lib/db";
import { SOCIAL_PLATFORMS } from "@/app/components/icons";

const SOCIAL_LINKS_SETTING_KEY = "social_links";

export { SOCIAL_PLATFORMS };

export const VALID_PLATFORMS = new Set(SOCIAL_PLATFORMS.map((p) => p.id));

export const DEFAULT_SOCIAL_LINKS = [
  {
    id: "social-github",
    platform: "github",
    label: "GitHub",
    url: "https://github.com/rfahur11",
    order: 1,
    isActive: true,
  },
  {
    id: "social-linkedin",
    platform: "linkedin",
    label: "LinkedIn",
    url: "https://www.linkedin.com/in/fahrur-rozi-k-336b04164/",
    order: 2,
    isActive: true,
  },
  {
    id: "social-whatsapp",
    platform: "whatsapp",
    label: "WhatsApp",
    url: "https://wa.me/62895380146029",
    order: 3,
    isActive: true,
  },
  {
    id: "social-x",
    platform: "x",
    label: "X (Twitter)",
    url: "https://x.com/FahrurR41870299",
    order: 4,
    isActive: true,
  },
  {
    id: "social-medium",
    platform: "medium",
    label: "Medium",
    url: "https://medium.com/@rfahrur6045",
    order: 5,
    isActive: true,
  },
];

export function isValidSocialUrl(url) {
  if (typeof url !== "string" || !url.trim()) return false;
  try {
    const parsed = new URL(url.trim());
    return ["http:", "https:", "mailto:"].includes(parsed.protocol);
  } catch {
    return false;
  }
}

export function validateSocialPayload(payload, { partial = false } = {}) {
  if (!payload || typeof payload !== "object") {
    throw new Error("Invalid request body");
  }

  const result = {};

  if (!partial || payload.platform !== undefined) {
    const platform = String(payload.platform || "").trim().toLowerCase();
    if (!VALID_PLATFORMS.has(platform)) {
      throw new Error(`Unsupported platform: ${platform || "(empty)"}`);
    }
    result.platform = platform;
  }

  if (!partial || payload.label !== undefined) {
    const label = String(payload.label || "").trim();
    if (!label) {
      throw new Error("Label is required");
    }
    result.label = label;
  }

  if (!partial || payload.url !== undefined) {
    const url = String(payload.url || "").trim();
    if (!isValidSocialUrl(url)) {
      throw new Error("URL must be a valid http://, https://, or mailto: link");
    }
    result.url = url;
  }

  if (payload.order !== undefined) {
    const order = Number(payload.order);
    if (!Number.isFinite(order)) {
      throw new Error("Order must be a valid number");
    }
    result.order = order;
  }

  if (payload.isActive !== undefined) {
    result.isActive = Boolean(payload.isActive);
  }

  return result;
}

export function sortSocialLinks(links) {
  return [...links].sort((a, b) => (a.order ?? 0) - (b.order ?? 0));
}

export async function getSocialLinks() {
  const raw = await getSetting(SOCIAL_LINKS_SETTING_KEY);
  if (raw === null || raw === undefined || raw === "") {
    return sortSocialLinks(DEFAULT_SOCIAL_LINKS);
  }

  const parsed = typeof raw === "string" ? JSON.parse(raw) : raw;
  if (!Array.isArray(parsed)) {
    throw new Error("Corrupted social_links setting: expected JSON array");
  }
  return sortSocialLinks(parsed);
}

export async function saveSocialLinks(links) {
  const sorted = sortSocialLinks(links);
  await updateSetting(SOCIAL_LINKS_SETTING_KEY, JSON.stringify(sorted));
  return sorted;
}
