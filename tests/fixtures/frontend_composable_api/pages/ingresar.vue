<script setup lang="ts">
const { api } = useApi()

async function cargar(id: string) {
  await useApi().api('/api/v1/users/ensure', usuarioSchema, { method: 'POST' })
  await api('/api/v1/users/me', usuarioSchema)
  await api(`/api/v1/things/${id}`, cosaSchema, {
    method: 'DELETE',
  })
}
</script>
