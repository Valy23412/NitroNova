def add_song_to_playlist(self, playlistId, SongChosen):
    ### Adds one song to the end of a playlist ###
    connection = self.connectDatabase()

    ### Find the highest position already used in this playlist ###
    Query = connection.execute("SELECT MAX(position) FROM playlist_songs WHERE playlist_id = ?", [playlistId])
    HighestPosition = Query.fetchone()[0]

    ### If the playlist is empty, this is song 1. Otherwise add one ###
    if HighestPosition is None:
        NextPosition = 1
    else:
        NextPosition = HighestPosition + 1

    ### INSERT OR IGNORE skips the insert if the song is already there instead of using an error that needs try/except, which will complicate the process ###
    Playlist_song = connection.execute("""INSERT OR IGNORE INTO playlist_songs
                                   (playlist_id, track_id, title, artist, artwork, position)
                                   VALUES (?, ?, ?, ?, ?, ?)""",
                                       (playlistId,
                                        SongChosen["id"],
                                        SongChosen["title"],
                                        SongChosen["user"]["name"],
                                        SongChosen["artwork"]["480x480"],
                                        NextPosition))

    connection.commit()

    ### Check whether the insert actually added a row ###
    if Playlist_song.rowcount == 1:
        Added = True  ### One row was inserted ###
    else:
        Added = False  ### Nothing was inserted, so it was a duplicate ###

    connection.close()
    return Added