<template>
  <header class="header">
    <h1>Автопарк</h1>
    <nav>
      <router-link to="/vehicles">Автомобили</router-link>
      <router-link to="/drivers">Водители</router-link>
      <router-link to="/trips">Рейсы</router-link>
      <router-link to="/maintenance">ТО</router-link>
      <router-link to="/analytics">Аналитика</router-link>
      <router-link to="/documents">Документы</router-link>
    </nav>
  </header>
</template>

<style scoped>
.header {
  background: #4CAF50;
  color: white;
  padding: 15px 20px;
  display: flex;
  flex-direction: column; /* Ставит название сверху, меню снизу */
  align-items: center;    /* Центрирует всё по горизонтали */
  gap: 15px;              /* Отступ между названием и меню */
}

.header h1 {
  margin: 0;
  font-size: 28px;
}

nav {
  display: flex;
  gap: 20px;              /* Расстояние между ссылками */
  flex-wrap: wrap;        /* Чтобы на телефонах ссылки переносились на новую строку */
  justify-content: center;
}

nav a {
  color: white;
  text-decoration: none;
  font-weight: bold;
  font-size: 16px;
}

nav a:hover {
  text-decoration: underline;
}
</style>