<template>
  <div class="p-6 max-w-md mx-auto bg-white rounded shadow">
    <h2 class="text-xl font-bold mb-4">Prototipo de Análisis</h2>

    <label class="block mb-2">Tipo de análisis:</label>
    <select v-model="analysisType" class="border px-3 py-2 rounded w-full mb-4">
      <option disabled value="">-- Selecciona --</option>
      <option v-for="opt in analysisOptions" :key="opt.value" :value="opt.value">
        {{ opt.label }}
      </option>
    </select>

    <button @click="executeAnalysis"
      class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 w-full">
      Ejecutar
    </button>
  </div>
</template>

<script setup>
import { ref } from "vue";

const analysisType = ref('');
const analysisOptions = ref([
  { label: 'Descriptivo', value: 'descriptive' },
  { label: 'Predictivo', value: 'predictive' },
  { label: 'Prescriptivo', value: 'prescriptive' },
]);

const executeAnalysis = () => {
  frappe.msgprint(`Ejecutando análisis: ${analysisType.value || 'ninguno seleccionado'}`);
};
</script>

<style scoped>
/* Puedes agregar CSS adicional si quieres */
</style>
