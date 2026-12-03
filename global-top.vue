<script setup>
// Header berjalan: nama sistem + nama bagian (frontmatter `bagian`), garis tipis, nomor halaman kanan bawah.
// Tidak tampil di sampul dan di slide ber-frontmatter `header: false` (penutup). HARUS global-top (pola dari asli-atau-hoaks).
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentSlideRoute, currentPage, total } = useNav()
const fm = computed(() => currentSlideRoute.value?.meta?.slide?.frontmatter || {})
</script>

<template>
  <template v-if="fm.layout !== 'cover' && fm.header !== false">
    <header class="absolute left-0 right-0 top-0 flex justify-between items-center"
            style="margin: 0 80px; padding: 26px 0 14px; border-bottom: 1px solid #e1e4ea; font-family: 'Plus Jakarta Sans', sans-serif">
      <img src="/logo-satuetam.png" alt="Satu Etam" style="height: 36px; width: auto; margin: -8px 0 -8px -4px">
      <span v-if="fm.bagian" style="font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #646a78">{{ fm.bagian }}</span>
    </header>
    <footer class="absolute right-0 bottom-0" style="padding: 0 80px 24px; font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #646a78">
      <span style="color: #4a5160">{{ String(currentPage).padStart(2, '0') }}</span> / {{ total }}
    </footer>
  </template>
</template>
