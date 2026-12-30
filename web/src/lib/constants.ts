// Centralized documentation URLs — all pointing to Mintlify at docs.elitea.ai
export const DOCS_BASE_URL = 'https://docs.elitea.ai'

export const DOCS_URLS = {
  home: DOCS_BASE_URL,
  gettingStarted: `${DOCS_BASE_URL}/getting-started/basic-scenarios`,
  // rn_current is a redirect in docs/docs.json (mintlify branch) that points to the latest release notes
  changelog: `${DOCS_BASE_URL}/release-notes/rn_current`,
  troubleshooting: `${DOCS_BASE_URL}/support/troubleshooting`,
  mcpServerStdio: `${DOCS_BASE_URL}/mcp/create-and-use-server-stdio`,
} as const
