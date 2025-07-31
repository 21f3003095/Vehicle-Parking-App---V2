import { createStore } from 'vuex'
import axios from 'axios'

const API_BASE = 'http://localhost:5000/api'

// Safe load from localStorage (avoid parsing errors)
let storedUser = null
try {
  const userString = localStorage.getItem('user')
  if (userString && userString !== 'undefined') {
    storedUser = JSON.parse(userString)
  }
} catch (e) {
  console.warn('Invalid user JSON in localStorage, clearing it...')
  localStorage.removeItem('user')
}

const store = createStore({
  state: {
    user: storedUser,
    token: localStorage.getItem('token') || null,
    parkingLots: [],
    reservations: [],
    allUsers: [],

    adminSummary: null },

  mutations: {
    // Auth
    SET_USER(state, payload) {
      state.user = payload.user
      state.token = payload.token || 'static-token'
      localStorage.setItem('user', JSON.stringify(payload.user))
      localStorage.setItem('token', payload.token || 'static-token')
    },
    LOGOUT(state) {
      state.user = null
      state.token = null
      localStorage.removeItem('user')
      localStorage.removeItem('token')
    },

    // Parking & Reservation
    SET_PARKING_LOTS(state, lots) {
      state.parkingLots = lots
    },
    SET_RESERVATIONS(state, reservations) {
      state.reservations = reservations
    },

    SET_ADMIN_SUMMARY(state, payload) {
      state.adminSummary = payload
    },

    SET_ALL_USERS(state, users) {
      state.allUsers = users
    },
    
  },

  actions: {
    // Auth
    async login({ commit }, credentials) {
      const res = await axios.post(`${API_BASE}/login`, credentials)
      const userPayload = {
        user: {
          id: res.data.user_id,
          is_admin: res.data.is_admin,
          username: credentials.username
        },
        token: 'static-token' 
      }
      commit('SET_USER', userPayload)
    },
    async register(_, data) {
      await axios.post(`${API_BASE}/register`, data)
    },
    logout({ commit }) {
      commit('LOGOUT')
    },

    // Parking Lots
    async fetchParkingLots({ commit }) {
      const res = await axios.get(`${API_BASE}/lots`)
      commit('SET_PARKING_LOTS', res.data)
    },
    async createParkingLot(_, lotData) {
      await axios.post(`${API_BASE}/lots`, lotData)
    },
    async deleteParkingLot(_, lotId) {
      await axios.delete(`${API_BASE}/lots/${lotId}`)
    },
    async updateParkingLot(_, { lotId, updatedData }) {
      await axios.put(`${API_BASE}/lots/${lotId}`, updatedData)
    },
   

    

    // Booking
    async bookSpot(_, { lotId, userId, vehicle_number }) {
      await axios.post(`${API_BASE}/book`, {
        lot_id: lotId,
        user_id: userId,
        vehicle_number: vehicle_number
      })
    },
   async releaseSpot({ commit }, reservationId) {
  try {
    await axios.post(`${API_BASE}/release/${reservationId}`)
  } catch (error) {
    console.error('API error:', error.response?.data || error.message)
    throw error
  }
},

    // Reservations
    async fetchReservations({ commit }, userId) {
  try {
    const res = await axios.get(`${API_BASE}/reservations/${userId}`)
    console.log('Fetched reservations:', res.data)
    commit('SET_RESERVATIONS', res.data)
  } catch (err) {
    console.error('Failed to fetch reservations:', err)
  }
},



    // Admin Summary
    async fetchAdminSummary({ commit }) {
      const res = await axios.get(`${API_BASE}/admin/summary`)
      commit('SET_ADMIN_SUMMARY', res.data)
    },

    async fetchUsers({ commit }) {
      const res = await axios.get(`${API_BASE}/users`)
      commit('SET_ALL_USERS', res.data)
    }
  },

  getters: {
    isAuthenticated: state => !!state.token,
    isAdmin: state => state.user && state.user.is_admin,
    getUser: state => state.user,

    availableLots: state => {
      return state.parkingLots.map(lot => ({
        ...lot,
        available: lot.available_spots ?? 0,
        occupied: (lot.number_of_spots ?? 0) - (lot.available_spots ?? 0)
      }))
    },
    userReservations: state => state.reservations,
    adminSummary: state => state.adminSummary,
    allUsers: state => state.allUsers
  }
})

export default store
