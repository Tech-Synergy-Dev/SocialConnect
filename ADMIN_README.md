# Social Network Admin Panel

## 🚀 Overview

This admin panel provides comprehensive management capabilities for your social network application. Administrators can view, manage, and moderate all users, posts, comments, and notifications from a centralized interface.

## 🔐 Accessing the Admin Panel

### Option 1: Using the Script (Recommended)
```bash
python create_admin.py
```
This will create a superuser account with:
- Username: `admin`
- Email: `admin@example.com`
- Password: (you'll be prompted to enter one)

### Option 2: Manual Creation
```bash
python manage.py createsuperuser
```

### Login
1. Start your Django server: `python manage.py runserver`
2. Navigate to: `http://127.0.0.1:8000/admin/`
3. Login with your superuser credentials

## 📊 Admin Dashboard Features

### Statistics Overview
- **Total Users**: Count of all registered users
- **Total Posts**: Count of all posts in the system
- **Total Comments**: Count of all comments
- **Total Notifications**: Count of all notifications

### Today's Activity
- **New Posts**: Posts created today
- **New Comments**: Comments posted today
- **New Users**: Users who joined today

### Recent Activity
- **Recent Posts**: Latest 5 posts with details
- **Recent Comments**: Latest 5 comments with context
- **Recent Users**: Latest 5 user registrations

## 👥 User Management

### User List View
- **Display Fields**: ID, Username, Email, Staff Status, Superuser Status, Post Count, Comment Count, Followers Count, Following Count, Join Date
- **Filters**: Staff Status, Superuser Status, Active Status, Join Date, Last Login
- **Search**: Username, Email, First Name, Last Name

### User Actions
- **Activate Users**: Enable selected user accounts
- **Deactivate Users**: Disable selected user accounts
- **Make Staff**: Grant staff privileges to selected users
- **Remove Staff**: Revoke staff privileges from selected users

### User Details
- **Profile Information**: Bio, Profile Picture, Followers
- **Related Data**: Posts, Comments, Notifications (inline view)
- **Account Settings**: Groups, Permissions, Password

## 📝 Post Management

### Post List View
- **Display Fields**: ID, Title, Poster, Date, Time, Likes Count, Dislikes Count, Comments Count, Has Image
- **Filters**: Post Date, Poster, Post Time
- **Search**: Title, Body, Poster Username

### Post Actions
- **Delete Posts**: Remove selected posts
- **Clear Likes/Dislikes**: Reset engagement metrics for selected posts

### Post Details
- **Content**: Title, Body, Poster
- **Media**: Post Image
- **Timing**: Post Date, Post Time
- **Statistics**: Likes, Dislikes, Comments Count
- **Comments**: Inline view of all comments on the post

## 💬 Comment Management

### Comment List View
- **Display Fields**: ID, Commenter, Post, Text Preview, Is Reply, Reply To, Created At, Reply Count
- **Filters**: Created At, Commenter, Post, Replying To
- **Search**: Text, Commenter Username, Post Title

### Comment Actions
- **Delete Comments**: Remove selected comments
- **Delete Replies**: Remove only reply comments

### Comment Details
- **Content**: Text, Commenter, Post
- **Reply Information**: Replying To, Is Reply, Reply Count
- **Timing**: Created At

## 🔔 Notification Management

### Notification List View
- **Display Fields**: ID, From User, To User, Content Preview, Type, Read Status, Time
- **Filters**: Read Status, Time, From User, To User
- **Search**: Content, From User Username, To User Username
- **Editable**: Read Status (can be changed directly in the list)

### Notification Actions
- **Mark as Read**: Mark selected notifications as read
- **Mark as Unread**: Mark selected notifications as unread
- **Delete Notifications**: Remove selected notifications

### Notification Details
- **Content**: Message content, From User, To User
- **Related Content**: Associated Post, Associated Comment
- **Status**: Read/Unread, Timestamp

## 🛠️ Admin Features

### Bulk Operations
- Select multiple items using checkboxes
- Apply actions to all selected items
- Confirmation dialogs for destructive actions

### Inline Editing
- View related data inline (e.g., comments within posts)
- Quick access to related information
- No need to navigate between different admin pages

### Advanced Filtering
- Multiple filter options for each model
- Date range filtering
- User relationship filtering

### Search Functionality
- Full-text search across relevant fields
- Search by username, email, post titles, etc.
- Real-time search results

## 📱 Responsive Design

The admin panel is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile devices

## 🔒 Security Features

- **Authentication Required**: Only superusers and staff can access
- **CSRF Protection**: Built-in Django security
- **Permission System**: Granular control over admin actions
- **Audit Trail**: All changes are logged

## 🚨 Troubleshooting

### Common Issues

1. **Can't Access Admin Panel**
   - Ensure you're logged in as a superuser
   - Check if the server is running
   - Verify the URL: `/admin/`

2. **Template Errors**
   - Make sure `templates/` directory is in `TEMPLATES['DIRS']`
   - Check if admin templates are properly extended

3. **Permission Denied**
   - Verify your user has `is_staff=True` and `is_superuser=True`
   - Check user permissions in the admin

### Getting Help

If you encounter issues:
1. Check Django error logs
2. Verify database migrations are applied
3. Ensure all required apps are in `INSTALLED_APPS`

## 📈 Performance Tips

- Use filters to narrow down large datasets
- Leverage search functionality for specific queries
- Use bulk actions for multiple items
- Monitor database performance with large datasets

## 🔄 Updates and Maintenance

The admin panel automatically updates when:
- New users register
- Posts are created
- Comments are added
- Notifications are generated

No manual refresh is required for real-time data.

---

**Happy Administering! 🎉**
