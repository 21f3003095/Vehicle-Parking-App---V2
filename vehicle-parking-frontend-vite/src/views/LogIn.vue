<template>
  <div class="login-wrapper">
    <div class="login-card">
      <h2 class="title">Welcome Back</h2>
      <p class="subtitle">Sign in to continue to your dashboard</p>

      <div v-if="error" class="error-box">{{ error }}</div>

      <form @submit.prevent="handleLogin" class="login-form">
        <label>Username</label>
        <input v-model="form.username" type="text" required />

        <label>Password</label>
        <input v-model="form.password" type="password" required />

        <button type="submit">Sign In</button>
      </form>

      <p class="footer-text">
        Don’t have an account?
        <router-link to="/register">Register here</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'

const form = reactive({ username: '', password: '' })
const error = ref(null)
const router = useRouter()
const store = useStore()

const handleLogin = async () => {
  error.value = null
  try {
    await store.dispatch('login', form)
    const user = store.getters.getUser

    if (user && user.is_admin) {
      router.push('/admin/dashboard')
    } else if (user) {
      router.push('/dashboard')
    } else {
      error.value = 'Unexpected login issue. Please try again.'
    }
  } catch (err) {
    error.value = 'Login failed. Please check your credentials.'
    console.error(err)
  }
}
</script>

<style scoped>
.login-wrapper {
  min-height: 100vh;
  background-color: #f4f6f8;
  display: flex;
  justify-content: center;
  align-items: flex-start; /* so it doesn't stick to center if you want spacing */
  padding: 80px 20px 20px; /* <— top padding added */
}

.login-card {
  width: 100%;
  max-width: 400px;
  background: #fff;
  padding: 32px;
  border-radius: 12px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  text-align: center;
}

.title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 8px;
  color: #333;
}

.subtitle {
  font-size: 14px;
  color: #666;
  margin-bottom: 24px;
}

.error-box {
  background: #ffe0e0;
  color: #b10000;
  padding: 10px;
  border-radius: 6px;
  margin-bottom: 16px;
  font-size: 14px;
}

.login-form {
  display: flex;
  flex-direction: column;
  text-align: left;
}

.login-form label {
  font-size: 14px;
  margin: 8px 0 4px;
  color: #444;
}

.login-form input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
  font-size: 15px;
}

.login-form button {
  margin-top: 20px;
  background-color: #2563eb;
  color: white;
  border: none;
  padding: 10px;
  font-weight: 500;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.3s;
}

.login-form button:hover {
  background-color: #1d4ed8;
}

.footer-text {
  margin-top: 24px;
  font-size: 13px;
  color: #555;
}

.footer-text a {
  color: #2563eb;
  text-decoration: none;
  font-weight: 500;
}

.footer-text a:hover {
  text-decoration: underline;
}
</style>
