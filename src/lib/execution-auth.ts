export interface AccessTokenRequest {
  signal: AbortSignal;
}
/** Connect an actual RS256-capable identity provider. Never persist bearer tokens here. */
export type AccessTokenProvider = (
  request: AccessTokenRequest,
) => Promise<string | null>;
export const noAccessToken: AccessTokenProvider = async () => null;
