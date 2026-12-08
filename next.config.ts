import type { NextConfig } from "next";
const nextConfig: NextConfig = {
  // Preserve the coordinator-owned project instructions.
  agentRules: false,
  experimental: { agentUpgrade: false },
};
export default nextConfig;
