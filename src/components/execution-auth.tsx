"use client";
import { createContext, useContext, type ReactNode } from "react";
import { noAccessToken, type AccessTokenProvider } from "@/lib/execution-auth";
const Context = createContext<AccessTokenProvider>(noAccessToken);
export function ExecutionAuthProvider({
  getAccessToken,
  children,
}: {
  getAccessToken: AccessTokenProvider;
  children: ReactNode;
}) {
  return <Context.Provider value={getAccessToken}>{children}</Context.Provider>;
}
export function useExecutionAccessToken() {
  return useContext(Context);
}
