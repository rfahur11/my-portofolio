"use client";

import React, { useState, useEffect, useCallback } from "react";
import { Mail, ArrowUp, Heart } from "lucide-react";
import { SOCIAL_ICON_MAP, WebsiteIcon } from "../icons";
import { useLanguage } from "@/lib/LanguageContext";

const Footer = () => {
  const { language } = useLanguage();

  const footerLinks = [
    { href: "#about", label: language === "id" ? "Tentang" : "About" },
    { href: "#projects", label: language === "id" ? "Proyek" : "Projects" },
    { href: "#experience", label: language === "id" ? "Pengalaman" : "Experience" },
    { href: "#skills", label: "Skills" },
    { href: "#contact", label: language === "id" ? "Kontak" : "Contact" },
  ];

  const [socialLinks, setSocialLinks] = useState([]);
  const [socialLoading, setSocialLoading] = useState(true);
  const [socialError, setSocialError] = useState("");

  const fetchSocialLinks = useCallback(async () => {
    setSocialLoading(true);
    setSocialError("");
    try {
      const res = await fetch("/api/social-links", { cache: "no-store" });
      if (!res.ok) throw new Error("Failed to load social links");
      const data = await res.json();
      setSocialLinks(Array.isArray(data) ? data.filter((item) => item.isActive !== false) : []);
    } catch (err) {
      setSocialError(err.message);
    } finally {
      setSocialLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchSocialLinks();
  }, [fetchSocialLinks]);

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <footer className="relative border-t border-[var(--border-color)]">
      <div className="container-custom px-4 sm:px-6 py-12">
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-8 mb-10">
          {/* Brand */}
          <div>
            <div className="mb-3">
              <span className="text-xl font-heading font-bold text-gradient">
                FR
              </span>
              <span className="text-xl font-heading font-light text-[var(--text-primary)] ml-1">
                .dev
              </span>
            </div>
            <p className="text-sm text-[var(--text-muted)] max-w-xs leading-relaxed">
              {language === "id" 
                ? "Membangun produk digital bermakna yang menciptakan keseimbangan antara kebutuhan pengguna dan tujuan bisnis."
                : "Building meaningful digital products that create an equilibrium between user needs and business goals."}
            </p>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-sm font-semibold text-[var(--text-primary)] uppercase tracking-wider mb-4">
              {language === "id" ? "Tautan Langsung" : "Quick Links"}
            </h4>
            <ul className="space-y-2">
              {footerLinks.map((link) => (
                <li key={link.href}>
                  <a
                    href={link.href}
                    className="text-sm text-[var(--text-muted)] hover:text-accent-blue transition-colors"
                  >
                    {link.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Social & Back to Top */}
          <div className="sm:col-span-2 lg:col-span-1">
            <h4 className="text-sm font-semibold text-[var(--text-primary)] uppercase tracking-wider mb-4">
              {language === "id" ? "Hubungi Saya" : "Connect"}
            </h4>
            <div className="flex flex-wrap gap-3 mb-6">
              {socialLoading ? (
                <span className="text-xs text-[var(--text-muted)]">Loading...</span>
              ) : socialError ? (
                <button
                  type="button"
                  onClick={fetchSocialLinks}
                  className="text-xs text-accent-rose hover:underline"
                >
                  Failed to load links. Retry
                </button>
              ) : (
                socialLinks.map((social) => {
                  const IconComponent = SOCIAL_ICON_MAP[social.platform] || WebsiteIcon;
                  return (
                    <a
                      key={social.id}
                      href={social.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      aria-label={social.label}
                      className="p-2.5 rounded-lg glass text-[var(--text-muted)] hover:text-accent-blue transition-all duration-300 hover:scale-110"
                    >
                      <IconComponent size={18} />
                    </a>
                  );
                })
              )}
              <a
                href="mailto:rfahrur6045@gmail.com"
                aria-label="Email"
                className="p-2.5 rounded-lg glass text-[var(--text-muted)] hover:text-accent-blue transition-all duration-300 hover:scale-110"
              >
                <Mail size={18} />
              </a>
            </div>

            <button
              onClick={scrollToTop}
              className="inline-flex items-center gap-2 text-sm text-[var(--text-muted)] hover:text-accent-blue transition-colors group"
            >
              <ArrowUp
                size={16}
                className="group-hover:-translate-y-1 transition-transform"
              />
              {language === "id" ? "Kembali ke atas" : "Back to top"}
            </button>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="pt-8 border-t border-[var(--border-color)] flex flex-col sm:flex-row items-center justify-between gap-4">
          <p className="text-xs text-[var(--text-muted)]">
            &copy; {new Date().getFullYear()} Fahrur Rozi. {language === "id" ? "Hak cipta dilindungi undang-undang." : "All rights reserved."}
          </p>
          <p className="text-xs text-[var(--text-muted)] flex items-center gap-1">
            {language === "id" ? "Dibuat dengan" : "Built with"} <Heart size={12} className="text-accent-rose fill-accent-rose" /> {language === "id" ? "menggunakan" : "using"} Next.js & TailwindCSS
          </p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
