<template>
  <div class="register-wrapper">
    <div class="register-card">
      <h2 class="title">Create Account</h2>
      <p class="subtitle">Sign up to get started with your dashboard</p>

      <div v-if="error" class="error-box">{{ error }}</div>

      <form @submit.prevent="handleRegister" class="register-form">
        <!-- Username -->
        <label>Username</label>
        <input v-model="form.username" type="text" required />

        <!-- Email -->
        <label>Email</label>
        <input v-model="form.email" type="email" placeholder="User@gmail.com" required/>

        <!-- Password -->
        <label>Password</label>
        <input v-model="form.password" type="password" required />

        <!-- Address -->
        <label>Address</label>
        <input v-model="form.address" type="text" placeholder="Full address" />

        <!-- Pincode -->
        <label>Pincode</label>
        <input
          v-model="form.pincode"
          type="text"
          maxlength="6"
          placeholder="6-digit PIN"
          pattern="[0-9]{6}"
        />

        <!-- Submit -->
        <button type="submit">Register</button>
      </form>

      <p class="footer-text">
        Already have an account?
        <router-link to="/login">Login here</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'

const form = reactive({
  username: '',
  email: '',
  password: '',
  address: '',
  pincode: ''
})

const error = ref(null)
const router = useRouter()
const store = useStore()

const handleRegister = async () => {
  error.value = null
  try {
    await store.dispatch('register', form)
    router.push('/login')
  } catch (err) {
    error.value = 'Registration failed. Please try again with a different username or check your inputs.'
    console.error(err)
  }
}
</script>

<style scoped>
.register-wrapper {
  min-height: 100vh;
  background-color: #f4f6f8;
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 80px 20px 20px;
}

.register-card {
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

.register-form {
  display: flex;
  flex-direction: column;
  text-align: left;
}

.register-form label {
  font-size: 14px;
  margin: 8px 0 4px;
  color: #444;
}

.register-form input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
  font-size: 15px;
}

.register-form button {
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

.register-form button:hover {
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
