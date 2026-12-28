// Sin useApi: un `api(...)` cualquiera no es una llamada a sellerty-api.
export function otro(api: (p: string) => void) {
  api('/api/v1/no-es-llamada')
}
