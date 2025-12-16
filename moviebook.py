import streamlit as st

st.set_page_config(page_title="Movie Booking System", layout="centered")

# ---------------- SESSION STATE ----------------
if "movies" not in st.session_state:
    st.session_state.movies = {}

# ---------------- FUNCTIONS ----------------
def add_movie(name, price, seats):
    st.session_state.movies[name] = {
        "price": price,
        "seats": seats
    }

def remove_movie(name):
    del st.session_state.movies[name]

def book_seats(movie, seats):
    st.session_state.movies[movie]["seats"] -= seats

# ---------------- UI ----------------
st.title("🎬 Movie Booking System")

mode = st.sidebar.selectbox("Select Mode", ["Operator", "Buyer"])

# ---------------- OPERATOR MODE ----------------
if mode == "Operator":
    st.header("🎥 Operator Panel")

    st.subheader("Add Movie")
    movie_name = st.text_input("Movie Name")
    ticket_price = st.number_input("Ticket Price", min_value=0)
    available_seats = st.number_input("Available Seats", min_value=0)

    if st.button("Add Movie"):
        if movie_name:
            add_movie(movie_name, ticket_price, available_seats)
            st.success(f"Movie '{movie_name}' added successfully!")
        else:
            st.error("Movie name cannot be empty")

    st.subheader("Remove Movie")
    if st.session_state.movies:
        movie_to_remove = st.selectbox("Select Movie", list(st.session_state.movies.keys()))
        if st.button("Remove Movie"):
            remove_movie(movie_to_remove)
            st.warning(f"Movie '{movie_to_remove}' removed")
    else:
        st.info("No movies available")

    st.subheader("Current Movies")
    st.json(st.session_state.movies)

# ---------------- BUYER MODE ----------------
elif mode == "Buyer":
    st.header("🎟️ Book Tickets")

    if not st.session_state.movies:
        st.warning("No movies available. Please check later.")
    else:
        movie = st.selectbox("Select Movie", list(st.session_state.movies.keys()))

        movie_data = st.session_state.movies[movie]
        st.write(f"💰 Price per seat: ₹{movie_data['price']}")
        st.write(f"🪑 Available seats: {movie_data['seats']}")

        seats = st.number_input(
            "Number of Seats",
            min_value=1,
            max_value=movie_data["seats"]
        )

        total_price = seats * movie_data["price"]
        st.info(f"Total Bill: ₹{total_price}")

        if st.button("Confirm Booking"):
            book_seats(movie, seats)
            st.success("🎉 Booking Confirmed!")
            st.write(f"Movie: {movie}")
            st.write(f"Seats Booked: {seats}")
            st.write(f"Total Paid: ₹{total_price}")
