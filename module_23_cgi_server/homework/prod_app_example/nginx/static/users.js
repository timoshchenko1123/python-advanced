fetch("/api/users")
  .then(response => response.json())
  .then(data => {
    const usersList = document.getElementById("users-list");

    data.users.forEach(user => {
      const item = document.createElement("li");
      item.textContent = `${user.id}: ${user.name}`;
      usersList.appendChild(item);
    });
  });