package com.example.data

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

@Dao
interface KeywordDao {
    @Query("SELECT * FROM keywords ORDER BY timestamp DESC")
    fun getAllKeywords(): Flow<List<Keyword>>

    @Insert(onConflict = OnConflictStrategy.IGNORE)
    suspend fun insertKeyword(keyword: Keyword)

    @Insert(onConflict = OnConflictStrategy.IGNORE)
    suspend fun insertKeywords(keywords: List<Keyword>)

    @Query("DELETE FROM keywords WHERE word = :word")
    suspend fun deleteKeyword(word: String)

    @Query("DELETE FROM keywords")
    suspend fun deleteAllKeywords()
}
